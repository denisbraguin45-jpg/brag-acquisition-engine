"""
BRAG — Instagram Prospecting Engine (Multi-Niche Client Acquisition System).
Implements:
- Multi-niche taxonomy (Automotivo, Náutico, Imobiliário, Construção/Arquitetura,
  Saúde/Estética, Serviços Especializados, Comércio/Varejo, Educação/Eventos, Turismo/Hospitalidade)
- Digital Presence Classification (A/B/C/D/E)
- Financial Capacity Classification (ALTA/MÉDIA/BAIXA/DESCONHECIDA)
- Explainable Lead Scoring (0-100): A(0-25) + B(0-25) + C(0-20) + D(0-20) + E(0-10) - penalties
- Commercial Classification: HOT LEAD (80-100), WARM LEAD (60-79), COLD LEAD (0-59), REVIEW
- Strict 3-Queue Distribution:
  - FILA 1 — WHATSAPP PRIORITÁRIO
  - FILA 2 — BLOCO DE LIGAÇÕES
  - FILA 3 — ENRIQUECIMENTO
"""
import csv
import json
import re
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any

MULTI_NICHE_TAXONOMY = {
    "Automotivo": ["concessionária", "revenda", "veículos", "carros", "motos", "caminhões", "estética automotiva", "blindadora", "peças", "multimarcas", "seminovos", "motors", "auto"],
    "Náutico": ["náutica", "lancha", "jet ski", "barco", "estaleiro", "marina", "yacht", "boat"],
    "Imobiliário": ["imobiliária", "imóveis", "corretor", "incorporadora", "construtora", "empreendimento"],
    "Construção e Arquitetura": ["arquitetura", "engenharia", "reforma", "móveis planejados", "esquadria", "energia solar", "piscina", "marcenaria"],
    "Saúde e Estética": ["odontológica", "odonto", "clínica", "estética", "cirurgia plástica", "dermatologia", "harmonização", "médica"],
    "Serviços Especializados": ["segurança eletrônica", "tecnologia", "consultoria", "climatização", "limpeza", "energia"],
    "Comércio e Varejo": ["móveis", "decoração", "iluminação", "equipamentos", "moda", "loja", "distribuidora"],
    "Educação e Eventos": ["escola", "curso", "idiomas", "buffet", "eventos", "cerimonial", "fotografia", "audiovisual"],
    "Turismo e Hospitalidade": ["viagem", "passeios", "hospedagem", "resort", "hotel", "pousada", "turismo"],
}

AGGREGATORS = (
    "linktr.ee", "wa.me", "whatsapp", "bit.ly", "instabio", "bio.link",
    "contate.me", "beacons.ai", "canva.com", "msha.ke", "heylink.me",
    "taplink.cc", "solo.to", "mercadolivre.com.br", "webmotors.com.br", "olx.com.br"
)


def classify_niche(raw_niche: str, name: str, bio: str) -> tuple[str, str]:
    text = f"{raw_niche} {name} {bio}".lower()
    for macro_niche, keywords in MULTI_NICHE_TAXONOMY.items():
        for kw in keywords:
            if kw in text:
                return macro_niche, raw_niche or macro_niche
    return "Outros / Descoberta", raw_niche or "Geral"


def classify_digital_presence(has_own_website: int, external_url: str, audit_status: str) -> tuple[str, str]:
    ext = (external_url or "").strip().lower()
    status = (audit_status or "").strip().lower()

    if not ext and has_own_website == 0:
        return "A", "Sem site próprio identificado (nenhum link externo na bio)."

    if ext and any(agg in ext for agg in AGGREGATORS):
        return "B", f"Somente WhatsApp ou agregador de links ({ext[:60]})."

    if status in ("broken", "non_functional", "third_party_only", "no_website"):
        return "C", f"Site identificado ({ext[:50]}), porém quebrado, incompleto ou de terceiros ({status})."

    if has_own_website == 1 and ext:
        return "D", f"Possui site próprio funcional ({ext[:60]})."

    return "E", "Não foi possível verificar com certeza a presença de site próprio."


def classify_financial_capacity(followers: int, posts: int, bio: str, macro_niche: str) -> tuple[str, str]:
    text = (bio or "").lower()
    high_value_signals = []
    if macro_niche in ("Automotivo", "Náutico", "Imobiliário", "Saúde e Estética"):
        high_value_signals.append(f"segmento de ticket alto ({macro_niche})")
    if any(w in text for w in ("unidade", "filial", "showroom", "loja física", "av.", "avenida", "cnpj", "anos", "desde", "premium", "luxo", "blindado")):
        high_value_signals.append("sinais de estrutura física/consolidação na bio")
    if posts >= 300:
        high_value_signals.append(f"operação comercial consistente ({posts} publicações)")

    if len(high_value_signals) >= 2:
        return "ALTA", "; ".join(high_value_signals)
    elif len(high_value_signals) == 1 or posts >= 50:
        return "MÉDIA", "; ".join(high_value_signals) if high_value_signals else f"perfil ativo ({posts} posts)"
    elif posts > 0:
        return "BAIXA", f"atividade limitada ({posts} posts)"
    return "DESCONHECIDA", "informações insuficientes no perfil"


def score_company(row: dict[str, Any]) -> dict[str, Any]:
    """
    Calculates 0-100 explainable score:
    A. Necessidade de site e presença digital (0-25)
    B. Capacidade financeira aparente (0-25)
    C. Atividade comercial e qualidade da operação (0-20)
    D. Oportunidade de aquisição de clientes (0-20)
    E. Qualidade e confiabilidade dos dados (0-10)
    """
    reasons = []
    penalties = 0

    # A. Necessidade de site (0-25)
    pres_code, pres_desc = classify_digital_presence(
        row.get("has_own_website", 0),
        row.get("external_url", ""),
        row.get("audit_status", ""),
    )
    if pres_code == "A":
        score_a = 25
    elif pres_code == "B":
        score_a = 23
    elif pres_code == "C":
        score_a = 18
    elif pres_code == "E":
        score_a = 10
    else:  # D
        score_a = 3
        penalties += 20
        reasons.append("Penalidade (-20): possui site próprio aparentemente adequado")
    reasons.append(f"Presença Digital ({pres_code}, {score_a}/25): {pres_desc}")

    # B. Capacidade financeira aparente (0-25)
    macro_niche, subniche = classify_niche(row.get("niche", ""), row.get("name", ""), row.get("biography", ""))
    fin_class, fin_evidence = classify_financial_capacity(
        row.get("followers_count") or 0,
        row.get("posts_count") or 0,
        row.get("biography", ""),
        macro_niche,
    )
    if fin_class == "ALTA":
        score_b = 24
    elif fin_class == "MÉDIA":
        score_b = 16
    elif fin_class == "BAIXA":
        score_b = 8
    else:
        score_b = 4
    reasons.append(f"Capacidade Financeira ({fin_class}, {score_b}/25): {fin_evidence}")

    # C. Atividade comercial e qualidade da operação (0-20)
    posts = row.get("posts_count") or 0
    latest_post = row.get("latest_post_date") or ""
    if latest_post >= "2026-06-15" and posts >= 100:
        score_c = 19
        reasons.append(f"Atividade Comercial (19/20): último post em {latest_post}, {posts} publicações")
    elif latest_post >= "2026-06-15":
        score_c = 14
        reasons.append(f"Atividade Comercial (14/20): ativo recentemente ({latest_post})")
    elif posts > 20:
        score_c = 8
        penalties += 15
        reasons.append("Penalidade (-15): sem postagem recente confirmada (<180 dias)")
    else:
        score_c = 2
        penalties += 25
        reasons.append("Penalidade (-25): conta inativa ou com pouquíssima atividade")

    # D. Oportunidade de aquisição de clientes (0-20)
    if macro_niche in ("Automotivo", "Náutico", "Imobiliário", "Saúde e Estética", "Construção e Arquitetura"):
        score_d = 18
    else:
        score_d = 13
    reasons.append(f"Oportunidade de Aquisição ({score_d}/20): nicho {macro_niche} com alta demanda digital")

    # E. Qualidade e confiabilidade dos dados (0-10)
    has_ig = bool(row.get("username"))
    has_phone = bool(row.get("phone_clean"))
    has_city = bool(row.get("city"))
    score_e = (4 if has_ig else 0) + (4 if has_phone else 0) + (2 if has_city else 0)
    if not has_phone:
        reasons.append(f"Confiabilidade dos Dados ({score_e}/10): falta telefone/WhatsApp público")
    else:
        reasons.append(f"Confiabilidade dos Dados ({score_e}/10): IG + contato + localização verificados")

    total = max(0, min(100, score_a + score_b + score_c + score_d + score_e - penalties))

    # Classificação comercial
    if not has_ig or (score_a <= 3):
        commercial_class = "COLD LEAD"
    elif total >= 80 and has_phone and pres_code in ("A", "B", "C"):
        commercial_class = "HOT LEAD"
    elif total >= 60 and has_ig:
        commercial_class = "WARM LEAD"
    elif score_e < 5:
        commercial_class = "REVIEW"
    else:
        commercial_class = "COLD LEAD"

    # Distribuição em 3 Filas
    if commercial_class == "HOT LEAD" and has_phone:
        queue = "FILA 1 — WHATSAPP PRIORITÁRIO"
    elif commercial_class in ("WARM LEAD", "HOT LEAD") and has_phone:
        queue = "FILA 2 — BLOCO DE LIGAÇÕES"
    else:
        queue = "FILA 3 — ENRIQUECIMENTO"

    # Observação personalizada baseada em evidências
    if commercial_class == "HOT LEAD":
        obs = (
            f"Empresa de {macro_niche} ({row.get('city', 'Brasil')}) com Instagram ativo "
            f"(@{row.get('username')}, {posts} posts), presença digital classe {pres_code} "
            f"e sinais de capacidade {fin_class}. Oportunidade clara de Landing Page / Showroom."
        )
        first_msg = (
            f"Olá, equipe da {row.get('name')}! Acompanhamos o trabalho de vocês no Instagram "
            f"(@{row.get('username')}) em {row.get('city', '')} e notamos que hoje o tráfego de "
            f"interessados não cai em uma página própria estruturada para conversão. "
            f"Preparamos uma proposta visual exclusiva para apresentar seus serviços/produtos. Posso enviar o link?"
        )
    else:
        obs = f"Lead {commercial_class} ({pres_code}) — {fin_class} capacidade financeira."
        first_msg = ""

    return {
        "company_name": row.get("name", ""),
        "instagram_username": row.get("username", ""),
        "instagram_url": f"https://instagram.com/{row.get('username', '')}" if row.get("username") else "",
        "macro_niche": macro_niche,
        "subniche": subniche,
        "city": row.get("city", ""),
        "state": row.get("state", ""),
        "country": row.get("country", "Brasil"),
        "followers_count": row.get("followers_count") or 0,
        "posts_count": posts,
        "latest_post_date": latest_post,
        "bio_link": row.get("external_url", ""),
        "digital_presence_class": pres_code,
        "digital_problem": pres_desc,
        "financial_capacity": fin_class,
        "financial_evidence": fin_evidence,
        "whatsapp": row.get("phone_clean", ""),
        "lead_score": total,
        "commercial_class": commercial_class,
        "queue": queue,
        "score_reasons": " | ".join(reasons),
        "personalized_observation": obs,
        "suggested_whatsapp_msg": first_msg,
        "source": row.get("source", "brag_lead_hunter.db"),
        "researched_at": datetime.now().strftime("%Y-%m-%d"),
        "contact_status": "Pendente",
    }


def run_engine_on_db(db_path: str, out_dir: str, limit: int = 200) -> dict[str, Any]:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute("""
        SELECT c.id, c.name, c.country, c.state, c.city, c.niche, c.has_own_website, c.source,
               s.username, s.biography, s.external_url, s.public_phone, s.followers_count, s.posts_count, s.latest_post_date,
               a.audit_status
        FROM COMPANIES c
        LEFT JOIN SOCIAL_PROFILES s ON c.id = s.company_id AND s.platform = 'instagram'
        LEFT JOIN AUDITS a ON c.id = a.company_id
        ORDER BY COALESCE(s.followers_count, 0) DESC
        LIMIT ?
    """, (limit,))

    rows = cur.fetchall()
    conn.close()

    results = []
    seen = set()
    for r in rows:
        d = dict(r)
        key = (d.get("username") or d.get("name") or "").lower().strip()
        if not key or key in seen:
            continue
        seen.add(key)

        raw_phone = d.get("public_phone") or ""
        if not raw_phone and d.get("biography"):
            m = re.search(r'(?:\(?(\d{2})\)?\s*)?(?:9\s*)?(\d{4})[-.\s]?(\d{4})', d["biography"])
            if m and m.group(1):
                raw_phone = f"55{m.group(1)}9{m.group(2)}{m.group(3)}"
        d["phone_clean"] = re.sub(r"\D", "", raw_phone)
        results.append(score_company(d))

    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    # Export JSON
    json_file = out_path / "prospecting_engine_output.json"
    json_file.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    # Export CSV
    csv_file = out_path / "prospecting_engine_output.csv"
    if results:
        with open(csv_file, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=list(results[0].keys()), delimiter=";")
            writer.writeheader()
            writer.writerows(results)

    summary = {
        "total_evaluated": len(results),
        "hot_leads": sum(1 for x in results if x["commercial_class"] == "HOT LEAD"),
        "warm_leads": sum(1 for x in results if x["commercial_class"] == "WARM LEAD"),
        "cold_leads": sum(1 for x in results if x["commercial_class"] == "COLD LEAD"),
        "review": sum(1 for x in results if x["commercial_class"] == "REVIEW"),
        "fila_1_whatsapp": sum(1 for x in results if x["queue"].startswith("FILA 1")),
        "fila_2_ligacoes": sum(1 for x in results if x["queue"].startswith("FILA 2")),
        "fila_3_enriquecimento": sum(1 for x in results if x["queue"].startswith("FILA 3")),
        "without_own_site": sum(1 for x in results if x["digital_presence_class"] in ("A", "B", "C")),
        "with_whatsapp": sum(1 for x in results if bool(x["whatsapp"])),
        "json_path": str(json_file),
        "csv_path": str(csv_file),
    }
    return summary

"""
BRAG — Hormozi-Based Offer & Acquisition Engine
Strategic Sales Intelligence Upgrade:
- Market Selection & Niche Ranking
- Buyer Intent Score (0-100) separated from ICP Score
- Value Equation & Grand Slam Offer Builder (Product 1/2/3)
- SPIN Selling Diagnostic Questions
- $100M Money Models Expansion Path
- Cialdini Ethical Persuasion Alignment
"""
import csv
import json
import re
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any

from backend.intelligence.prospecting_engine import (
    classify_digital_presence,
    classify_financial_capacity,
    classify_niche,
    score_company,
)

# 1. HORMOZI — MARKET SELECTION (RANKING DE NICHOS)
NICHE_MARKET_MODELS = {
    "Automotivo": {
        "market_rank": 1,
        "buyer_profile": "Donos de revendas multimarcas, blindadoras e concessionárias independentes",
        "most_frequent_problem": "Estoque exibido apenas no feed do Instagram, sem busca por modelo/ano/preço no celular",
        "most_expensive_problem": "Perda de compradores high-ticket que desistem por não encontrarem especificações e atendimento rápido",
        "entry_solution": "Showroom Digital Automotivo com catálogo filtrável e captação direta no WhatsApp (Produto 1)",
        "expansion_solution": "CRM de atendimento + follow-up automático de leads + integração de estoque (Produto 2 & 3)",
        "commercial_argument": "Transformar o tráfego do Instagram em visitas agendadas no pátio com vitrine própria",
        "recurrence_potential": "ALTO (atualização de estoque, campanhas e CRM mensal)",
    },
    "Náutico": {
        "market_rank": 2,
        "buyer_profile": "Brokers náuticos, marinas, revendas de lanchas e jet skis",
        "most_frequent_problem": "Embarcações de alto valor divulgadas apenas em posts avulsos ou Linktree genérico",
        "most_expensive_problem": "Ciclo de venda travado por falta de ficha técnica organizada e qualificação prévia do comprador",
        "entry_solution": "Showroom Náutico com galeria em alta definição, ficha técnica e solicitação de proposta (Produto 1)",
        "expansion_solution": "Qualificação automática de interessados + CRM de brokers + agendamento de test-drive (Produto 2)",
        "commercial_argument": "Apresentação compatível com ticket de R$ 300k–R$ 5M+ e captação qualificada",
        "recurrence_potential": "ALTO (gestão contínua de embarcações e CRM)",
    },
    "Saúde e Estética": {
        "market_rank": 3,
        "buyer_profile": "Sócios de clínicas odontológicas, dermatológicas, cirurgia plástica e estética avançada",
        "most_frequent_problem": "Pacientes chegam pelo Instagram e caem em WhatsApp sobrecarregado sem entender procedimentos",
        "most_expensive_problem": "Horários ociosos na agenda e curiosos tomando tempo da recepção",
        "entry_solution": "Página de Procedimentos & Agendamento Direto com qualificação prévia (Produto 1)",
        "expansion_solution": "Agente de IA para triagem e confirmação de consultas + CRM de retorno (Produto 2 & 3)",
        "commercial_argument": "Filtrar curiosos e aumentar agendamentos de procedimentos de maior margem",
        "recurrence_potential": "ALTO (recorrência mensal de automação e CRM)",
    },
    "Imobiliário": {
        "market_rank": 4,
        "buyer_profile": "Imobiliárias boutique, incorporadoras e corretores de alto padrão",
        "most_frequent_problem": "Imóveis divulgados em reels sem página própria com filtros, planta e localização",
        "most_expensive_problem": "Leads perdidos por falta de acompanhamento estruturado entre múltiplos corretores",
        "entry_solution": "Vitrine de Imóveis Selecionados com formulário de qualificação (Produto 1)",
        "expansion_solution": "CRM imobiliário + distribuição automática de leads + follow-up (Produto 2)",
        "commercial_argument": "Organizar captação de compradores qualificados sem depender só de portais caros",
        "recurrence_potential": "ALTO (novos empreendimentos e CRM)",
    },
    "Construção e Arquitetura": {
        "market_rank": 5,
        "buyer_profile": "Escritórios de arquitetura, energia solar, móveis planejados e piscinas",
        "most_frequent_problem": "Portfólio visual forte no Instagram, mas sem ambiente próprio para solicitar orçamento",
        "most_expensive_problem": "Orçamentos desqualificados e demora no primeiro retorno comercial",
        "entry_solution": "Portfólio Digital & Página de Orçamento Qualificado (Produto 1)",
        "expansion_solution": "Pré-qualificação automatizada de projetos + CRM de propostas (Produto 2 & 3)",
        "commercial_argument": "Receber pedidos de orçamento já com metragem, cidade e escopo definidos",
        "recurrence_potential": "MÉDIO/ALTO",
    },
}

DEFAULT_MARKET_MODEL = {
    "market_rank": 6,
    "buyer_profile": "Empresários e gestores comerciais de serviços/comércio especializado",
    "most_frequent_problem": "Dependência exclusiva de Instagram e WhatsApp manual para apresentar oferta",
    "most_expensive_problem": "Perda de oportunidades por falta de clareza na oferta e acompanhamento",
    "entry_solution": "Landing Page de Conversão & Captação Estruturada (Produto 1)",
    "expansion_solution": "CRM + Follow-up automatizado (Produto 2)",
    "commercial_argument": "Estruturar canal próprio de aquisição previsível",
    "recurrence_potential": "MÉDIO",
}


def compute_buyer_intent_score(row: dict[str, Any], base_eval: dict[str, Any]) -> dict[str, Any]:
    """
    Buyer Intent Score (0-100):
    - Capacidade financeira: 0-25
    - Necessidade digital: 0-25
    - Atividade comercial: 0-15
    - Potencial de retorno percebido: 0-15
    - Facilidade de contato com decisor: 0-10
    - Evidências de intenção ou investimento digital: 0-10
    """
    fin_class = base_eval["financial_capacity"]
    pres_code = base_eval["digital_presence_class"]
    posts = base_eval["posts_count"]
    latest_post = base_eval["latest_post_date"]
    has_phone = bool(base_eval["whatsapp"])
    bio_link = (base_eval["bio_link"] or "").lower()
    macro_niche = base_eval["macro_niche"]

    # 1. Capacidade financeira (0-25)
    cap_score = 24 if fin_class == "ALTA" else (16 if fin_class == "MÉDIA" else (8 if fin_class == "BAIXA" else 4))

    # 2. Necessidade digital (0-25)
    nec_score = 25 if pres_code == "A" else (23 if pres_code == "B" else (18 if pres_code == "C" else (10 if pres_code == "E" else 3)))

    # 3. Atividade comercial (0-15)
    act_score = 15 if (latest_post >= "2026-06-15" and posts >= 100) else (10 if latest_post >= "2026-06-15" else 4)

    # 4. Potencial de retorno percebido (0-15)
    ret_score = 14 if macro_niche in ("Automotivo", "Náutico", "Saúde e Estética", "Imobiliário") else 10

    # 5. Facilidade de contato com decisor (0-10)
    contact_score = 10 if has_phone else 2

    # 6. Evidências de intenção ou investimento digital (0-10)
    intent_score = 8 if any(k in bio_link for k in ("linktr.ee", "beacons", "wa.me", "whatsapp")) else (4 if bio_link else 2)

    total_intent = cap_score + nec_score + act_score + ret_score + contact_score + intent_score

    if total_intent >= 80:
        intent_label = "PRIORIDADE MÁXIMA"
    elif total_intent >= 60:
        intent_label = "OPORTUNIDADE COMERCIAL"
    elif total_intent >= 40:
        intent_label = "OPORTUNIDADE EM OBSERVAÇÃO"
    else:
        intent_label = "BAIXA PRIORIDADE"

    confidence = "ALTA" if (has_phone and latest_post >= "2026-06-15") else ("MÉDIA" if latest_post else "BAIXA")

    return {
        "buyer_intent_score": total_intent,
        "buyer_intent_class": intent_label,
        "buying_capacity": fin_class,
        "digital_need": f"Classe {pres_code}",
        "observed_intent_evidence": "Usa agregador/WhatsApp na bio indicando captação ativa" if intent_score >= 8 else "Sem evidência explícita de funil na bio",
        "data_quality": "COMPLETA" if has_phone else "INCOMPLETA (sem telefone)",
        "evaluation_confidence": confidence,
    }


def build_grand_slam_offer(base_eval: dict[str, Any], intent: dict[str, Any]) -> dict[str, Any]:
    macro = base_eval["macro_niche"]
    model = NICHE_MARKET_MODELS.get(macro, DEFAULT_MARKET_MODEL)
    pres = base_eval["digital_presence_class"]

    # Escolher linha de produto aderente
    if pres in ("A", "B", "C"):
        recommended_product = "PRODUTO 1 — DIGITAL PRESENCE"
        expansion_product = "PRODUTO 2 — GROWTH SYSTEMS (CRM + WhatsApp)"
    else:
        recommended_product = "PRODUTO 2 — GROWTH SYSTEMS"
        expansion_product = "PRODUTO 3 — BUSINESS AUTOMATION (IA + Follow-up)"

    offer = {
        "observed_problem": base_eval["digital_problem"],
        "commercial_consequence": model["most_expensive_problem"],
        "dream_outcome": model["commercial_argument"],
        "recommended_product": recommended_product,
        "recommended_solution": model["entry_solution"],
        "brag_delivery": "Estrutura pronta com design sob medida para o nicho, mobile-first, botões de conversão direta e onboarding simplificado.",
        "estimated_time_delay": "5 a 7 dias úteis após envio dos materiais básicos",
        "available_proof": "Demonstração funcional personalizada no ar antes da contratação",
        "risk_reduction": "Aprovação visual prévia da demonstração sem compromisso",
        "next_commercial_step": "Enviar link da demonstração personalizada via WhatsApp" if base_eval["whatsapp"] else "Enriquecer telefone do decisor antes da abordagem",
        "money_model_expansion": f"{model['entry_solution']} -> {expansion_product} -> Recorrência ({model['recurrence_potential']})",
    }
    return offer


def build_spin_questions(base_eval: dict[str, Any]) -> dict[str, str]:
    macro = base_eval["macro_niche"]
    return {
        "situation": f"Hoje, quando um cliente vê uma publicação da {base_eval['company_name']} no Instagram, por onde ele vê as opções disponíveis e pede orçamento?",
        "problem": "Vocês sentem que o atendimento no WhatsApp acaba ficando sobrecarregado respondendo dúvidas básicas que poderiam já estar organizadas em uma vitrine?",
        "implication": "Quantos interessados de alto valor acabam esfriando ou fechando com outro concorrente quando não encontram as informações rápidas no celular?",
        "need_payoff": f"Se vocês tivessem um ambiente próprio de {macro} conectado direto ao WhatsApp da equipe, isso ajudaria a filtrar curiosos e acelerar o fechamento?",
    }


def run_hormozi_upgrade_test(db_path: str, out_dir: str, limit: int = 100) -> dict[str, Any]:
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

    reports = []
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

        base_eval = score_company(d)
        intent = compute_buyer_intent_score(d, base_eval)
        offer = build_grand_slam_offer(base_eval, intent)
        spin = build_spin_questions(base_eval)

        reports.append({
            **base_eval,
            **intent,
            **offer,
            "spin_situation": spin["situation"],
            "spin_problem": spin["problem"],
            "spin_implication": spin["implication"],
            "spin_need_payoff": spin["need_payoff"],
        })

    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    json_file = out_path / "hormozi_100_leads_report.json"
    json_file.write_text(json.dumps(reports, indent=2, ensure_ascii=False), encoding="utf-8")

    csv_file = out_path / "hormozi_100_leads_report.csv"
    if reports:
        with open(csv_file, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=list(reports[0].keys()), delimiter=";")
            writer.writeheader()
            writer.writerows(reports)

    # Metrics
    niche_counts = {}
    for x in reports:
        n = x["macro_niche"]
        niche_counts[n] = niche_counts.get(n, 0) + 1

    incomplete_count = sum(1 for x in reports if x["data_quality"].startswith("INCOMPLETA"))
    avg_intent = round(sum(x["buyer_intent_score"] for x in reports) / len(reports), 1) if reports else 0

    return {
        "total_tested": len(reports),
        "avg_buyer_intent_score": avg_intent,
        "prioridade_maxima_80_100": sum(1 for x in reports if x["buyer_intent_class"] == "PRIORIDADE MÁXIMA"),
        "oportunidade_comercial_60_79": sum(1 for x in reports if x["buyer_intent_class"] == "OPORTUNIDADE COMERCIAL"),
        "observacao_40_59": sum(1 for x in reports if x["buyer_intent_class"] == "OPORTUNIDADE EM OBSERVAÇÃO"),
        "baixa_prioridade_0_39": sum(1 for x in reports if x["buyer_intent_class"] == "BAIXA PRIORIDADE"),
        "incomplete_data_rate": f"{round((incomplete_count / len(reports)) * 100, 1)}%" if reports else "0%",
        "niches_breakdown": niche_counts,
        "json_path": str(json_file),
        "csv_path": str(csv_file),
    }

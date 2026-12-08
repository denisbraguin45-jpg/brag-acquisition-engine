"""
BRAG — Daily 200-Lead Prospecting & Demo Robot (24h Automation)
- Selects 200 qualified companies per day (WhatsApp, Instagram, Email, or Phone)
- Scores with Hormozi Buyer Intent Score & ICP Score
- Generates 200 custom HTML showroom demos
- Updates SQLite SALES_LEADS, sales_distribution_400.json, database_all_demos.json
- Sets daily goal: 200 contacts/day | 5% conversion target (10 deals/day)
"""
import csv
import json
import re
import sqlite3
import sys
import urllib.parse
from datetime import datetime
from pathlib import Path

BASE = Path("D:/app/brag-lead-hunter")
sys.path.insert(0, str(BASE))

from backend.demo_builder import build_outreach_assets, render_demo_html
from backend.intelligence.hormozi_engine import (
    build_grand_slam_offer,
    build_spin_questions,
    compute_buyer_intent_score,
)
from backend.intelligence.prospecting_engine import score_company


def get_archetype_and_niche(segment: str, name: str):
    seg = (segment or "").lower()
    nm = (name or "").lower()
    if any(k in seg or k in nm for k in ("náutica", "nautica", "boat", "marina", "lancha", "jet")):
        return "nautical", "P4 — Náutica premium"
    if any(k in seg or k in nm for k in ("superesportivos", "luxo", "import", "exotic", "motorsport")):
        return "supercars", "P2 — Luxo e superesportivos"
    if "blindad" in seg or "blindad" in nm:
        return "armored", "P1 — Blindados e Revendas Premium"
    return "multibrand", "P1 — Revendas premium e multimarcas"


def run_daily_200_pipeline():
    db_path = BASE / "data/brag_lead_hunter.db"
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    cur.execute("""
        SELECT c.id, c.name, c.country, c.state, c.city, c.niche, c.has_own_website, c.source,
               s.username, s.biography, s.external_url, s.public_phone, s.public_email,
               s.followers_count, s.posts_count, s.latest_post_date,
               a.audit_status
        FROM COMPANIES c
        LEFT JOIN SOCIAL_PROFILES s ON c.id = s.company_id AND s.platform = 'instagram'
        LEFT JOIN AUDITS a ON c.id = a.company_id
        WHERE s.username IS NOT NULL AND s.username != ''
        ORDER BY COALESCE(s.followers_count, 0) DESC
    """)
    rows = cur.fetchall()

    selected = []
    seen_ig = set()
    seen_name = set()
    seen_phone = set()
    seen_slug = set()

    for r in rows:
        if len(selected) >= 200:
            break
        d = dict(r)
        u_clean = (d.get("username") or "").lower().strip().replace("@", "")
        n_clean = re.sub(r"\s+", " ", (d.get("name") or "").lower().strip())
        if not u_clean or not n_clean or u_clean in seen_ig or n_clean in seen_name:
            continue

        # Extract phone/whatsapp if available
        raw_phone = d.get("public_phone") or ""
        if not raw_phone and d.get("biography"):
            m = re.search(r'(?:\(?(\d{2})\)?\s*)?(?:9\s*)?(\d{4})[-.\s]?(\d{4})', d["biography"])
            if m and m.group(1):
                raw_phone = f"55{m.group(1)}9{m.group(2)}{m.group(3)}"
        if not raw_phone and d.get("external_url"):
            wm = re.search(r'wa\.me/(\d+)', d["external_url"]) or re.search(r'phone(?:Number)?=(\d+)', d["external_url"])
            if wm:
                raw_phone = wm.group(1)

        digits = re.sub(r"\D", "", raw_phone)
        if len(digits) in (10, 11) and not digits.startswith("55"):
            digits = "55" + digits
        if digits and digits in seen_phone:
            continue

        slug_candidate = f"showroom-{u_clean.replace('_', '-').replace('.', '-')}"
        if slug_candidate in seen_slug:
            continue

        seen_ig.add(u_clean)
        seen_name.add(n_clean)
        if digits:
            seen_phone.add(digits)
        seen_slug.add(slug_candidate)
        d["phone_clean"] = digits

        # Determine primary outreach channel
        email = (d.get("public_email") or "").strip()
        if digits:
            outreach_channel = "WhatsApp + Instagram"
        elif email:
            outreach_channel = "Email + Instagram"
        else:
            outreach_channel = "Instagram Direct"

        base_eval = score_company(d)
        intent = compute_buyer_intent_score(d, base_eval)
        offer = build_grand_slam_offer(base_eval, intent)
        spin = build_spin_questions(base_eval)

        idx = len(selected) + 1
        owner = "bruce" if idx % 2 == 1 else "gabriel"
        owner_name = "Bruce" if owner == "bruce" else "Gabriel"
        partner_rank = (idx + 1) // 2

        slug = f"showroom-{u_clean.replace('_', '-').replace('.', '-')}"
        short_name = d["name"].split("|")[0].split("-")[0].strip()
        city = d.get("city") or "São Paulo"
        state = d.get("state") or "SP"
        archetype, niche = get_archetype_and_niche(d.get("niche", ""), d["name"])

        p_core = digits.replace("55", "", 1) if digits.startswith("55") and len(digits) > 11 else digits
        if len(p_core) == 11:
            phone_display = f"({p_core[:2]}) {p_core[2:7]}-{p_core[7:]}"
        elif len(p_core) == 10:
            phone_display = f"({p_core[:2]}) {p_core[2:6]}-{p_core[6:]}"
        else:
            phone_display = "Via Instagram Direct"

        lead_dict = {
            "id": f"daily200-{idx:03d}",
            "name": d["name"],
            "short_name": short_name,
            "slug": slug,
            "niche": niche,
            "city": city,
            "state": state,
            "score": intent["buyer_intent_score"],
            "priority_class": "A" if intent["buyer_intent_score"] >= 80 else "B",
            "instagram_username": u_clean,
            "instagram_url": f"https://instagram.com/{u_clean}",
            "whatsapp_phone": digits,
            "phone_clean": digits,
            "phone": phone_display,
            "archetype": archetype,
            "owner": owner,
            "owner_name": owner_name,
            "owner_label": f"Fila {owner_name}",
            "partner_rank": partner_rank,
            "followers_count": d.get("followers_count") or 5000,
            "instagram_bio": d.get("biography") or f"Especialistas em {niche} em {city}/{state}.",
            "recommended_offer": offer["recommended_solution"],
            "diagnosis": base_eval["digital_problem"],
        }

        outreach = build_outreach_assets(
            lead_dict,
            rank=partner_rank,
            base_url="https://brag-showroom-demos.vercel.app",
            public_demo_base="https://brag-showroom-demos.vercel.app",
        )

        msg_wa = (
            f"Olá, diretoria da *{short_name}*! Tudo bem?\n\n"
            f"Acompanhamos a operação de vocês no Instagram (@{u_clean}) em {city}/{state} "
            f"e projetamos uma *demonstração funcional exclusiva do novo Showroom Digital da {short_name}*:\n\n"
            f"https://brag-showroom-demos.vercel.app/{slug}\n\n"
            f"Podem abrir direto no celular para testar. Se fizer sentido ativarmos essa estrutura oficial, fico à disposição!"
        )
        wa_url = f"https://wa.me/{digits}?text={urllib.parse.quote(msg_wa)}" if digits else f"https://instagram.com/{u_clean}"

        outreach["whatsapp_message"] = msg_wa
        outreach["whatsapp_send_url"] = wa_url
        outreach["demo_url"] = f"https://brag-showroom-demos.vercel.app/{slug}"

        # Render HTML demo
        html_demo = render_demo_html(lead_dict, rank=partner_rank, outreach=outreach)
        demo_dir = BASE / "demos" / slug
        demo_dir.mkdir(parents=True, exist_ok=True)
        (demo_dir / "index.html").write_text(html_demo, encoding="utf-8")

        selected.append({
            "slug": slug,
            "company_name": d["name"],
            "short_name": short_name,
            "contact_name": "Diretoria Comercial",
            "segment": niche,
            "archetype": archetype,
            "city": city,
            "state": state,
            "phone": phone_display,
            "whatsapp_e164": digits,
            "email": email,
            "outreach_channel": outreach_channel,
            "instagram_username": u_clean,
            "instagram_handle": f"@{u_clean}",
            "instagram_url": f"https://instagram.com/{u_clean}",
            "website_url": "",
            "demo_url": f"https://brag-showroom-demos.vercel.app/{slug}",
            "score": intent["buyer_intent_score"],
            "priority": "A" if intent["buyer_intent_score"] >= 80 else "B",
            "potential_tier": "P1",
            "assigned_vendor": owner,
            "vendor_rank": partner_rank,
            "classification": "HOT" if intent["buyer_intent_score"] >= 80 else "WARM",
            "stage": "novo_lead",
            "calls_made": 0,
            "calls_answered": 0,
            "decision_maker_contacted": 0,
            "demo_presented": 0,
            "interested": 0,
            "proposal_sent": 0,
            "negotiation_opened": 0,
            "deal_closed": 0,
            "deal_value": 0.0,
            "last_interaction_at": None,
            "next_action": f"Outreach via {outreach_channel} + Enviar Demo",
            "scheduled_callback_at": None,
            "notes": f"Canal: {outreach_channel} | Intent: {intent['buyer_intent_score']} ({intent['buyer_intent_class']}) | Oferta: {offer['recommended_product']}",
            "whatsapp_message": msg_wa,
            "whatsapp_send_url": wa_url,
            "meeting_scheduled_at": None,
            "meeting_notes": "",
            "meeting_link": "",
            "spin_question": spin["situation"],
        })

    # Update JSONs
    (BASE / "demos/sales_distribution_400.json").write_text(
        json.dumps(selected, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (BASE / "demos/database_all_demos.json").write_text(
        json.dumps(selected, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Update SQLite SALES_LEADS
    cur.execute("DELETE FROM SALES_LEADS")
    for lead in selected:
        cur.execute("""
            INSERT INTO SALES_LEADS (
                slug, company_name, contact_name, segment, city, state,
                phone, whatsapp_e164, instagram_username, instagram_url,
                website_url, demo_url, score, priority, potential_tier,
                assigned_vendor, vendor_rank, classification, stage,
                calls_made, calls_answered, decision_maker_contacted,
                demo_presented, interested, proposal_sent, negotiation_opened,
                deal_closed, deal_value, last_interaction_at, next_action,
                scheduled_callback_at, notes, created_at, updated_at,
                whatsapp_message, whatsapp_send_url, meeting_scheduled_at,
                meeting_notes, meeting_link
            ) VALUES (
                ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?,
                ?, ?, ?, ?, ?,
                ?, ?, ?, ?,
                0, 0, 0,
                0, 0, 0, 0,
                0, 0.0, NULL, ?,
                NULL, ?, datetime('now'), datetime('now'),
                ?, ?, NULL,
                '', ''
            )
        """, (
            lead["slug"], lead["company_name"], lead["contact_name"], lead["segment"], lead["city"], lead["state"],
            lead["phone"], lead["whatsapp_e164"], lead["instagram_username"], lead["instagram_url"],
            lead["website_url"], lead["demo_url"], lead["score"], lead["priority"], lead["potential_tier"],
            lead["assigned_vendor"], lead["vendor_rank"], lead["classification"], lead["stage"],
            lead["next_action"], lead["notes"],
            lead["whatsapp_message"], lead["whatsapp_send_url"],
        ))
    conn.commit()
    conn.close()

    # Export CSV & JSON for today's 200 leads
    exports_dir = BASE / "exports"
    exports_dir.mkdir(parents=True, exist_ok=True)
    (exports_dir / "daily_200_leads_today.json").write_text(
        json.dumps(selected, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    with open(exports_dir / "daily_200_leads_today.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(selected[0].keys()), delimiter=";")
        writer.writeheader()
        writer.writerows(selected)

    print(f"SUCCESS: {len(selected)} leads & 200 custom demos generated and integrated!")
    print(f"Daily Goal: 200 contacts | 5% Conversion Target = 10 deals/day")


if __name__ == "__main__":
    run_daily_200_pipeline()

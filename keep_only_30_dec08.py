import json, sqlite3
from pathlib import Path

BASE = Path("D:/app/brag-lead-hunter")

with open(BASE / "new_30_demos_dec08.json", "r", encoding="utf-8") as f:
    new_demos = json.load(f)

sales_list = []
for lead in new_demos:
    sales_record = {
        "slug": lead["slug"],
        "company_name": lead["company_name"],
        "contact_name": lead["contact_name"],
        "segment": lead["segment"],
        "city": lead["city"],
        "state": lead["state"],
        "phone": lead["phone"],
        "whatsapp_e164": lead["whatsapp_e164"],
        "instagram_username": lead["instagram_username"],
        "instagram_handle": f"@{lead['instagram_username']}",
        "instagram_url": lead["instagram_url"],
        "website_url": "",
        "demo_url": lead["demo_url"],
        "score": lead["score"],
        "priority": lead["priority"],
        "potential_tier": lead["potential_tier"],
        "assigned_vendor": lead["assigned_vendor"],
        "vendor_rank": lead["vendor_rank"],
        "classification": lead["classification"],
        "stage": lead["stage"],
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
        "next_action": lead["next_action"],
        "scheduled_callback_at": None,
        "notes": lead["notes"],
        "whatsapp_message": lead["whatsapp_message"],
        "whatsapp_send_url": lead["whatsapp_send_url"],
        "meeting_scheduled_at": None,
        "meeting_notes": "",
        "meeting_link": ""
    }
    sales_list.append(sales_record)

with open(BASE / "demos/sales_distribution_400.json", "w", encoding="utf-8") as f:
    json.dump(sales_list, f, indent=2, ensure_ascii=False)

with open(BASE / "demos/database_all_demos.json", "w", encoding="utf-8") as f:
    json.dump(new_demos, f, indent=2, ensure_ascii=False)

conn = sqlite3.connect(BASE / "data/brag_lead_hunter.db")
cur = conn.cursor()
cur.execute("DELETE FROM SALES_LEADS")

for lead in new_demos:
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
            ?, ?, ?,
            ?, ?, ?, ?,
            ?, ?, ?, ?,
            ?, ?, datetime('now'), datetime('now'),
            ?, ?, ?,
            ?, ?
        )
    """, (
        lead["slug"], lead["company_name"], lead["contact_name"], lead["segment"], lead["city"], lead["state"],
        lead["phone"], lead["whatsapp_e164"], lead["instagram_username"], lead["instagram_url"],
        lead["website_url"], lead["demo_url"], lead["score"], lead["priority"], lead["potential_tier"],
        lead["assigned_vendor"], lead["vendor_rank"], lead["classification"], lead["stage"],
        0, 0, 0,
        0, 0, 0, 0,
        0, 0.0, None, lead["next_action"],
        None, lead["notes"],
        lead["whatsapp_message"], lead["whatsapp_send_url"], None,
        "", ""
    ))

conn.commit()
cur.execute("SELECT count(*) FROM SALES_LEADS")
print("Total SALES_LEADS now:", cur.fetchone()[0])
conn.close()

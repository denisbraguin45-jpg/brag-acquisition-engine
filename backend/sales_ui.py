import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from backend.sales_service import SCRIPTS

def render_sales_module_html() -> str:
    scripts_json = json.dumps(SCRIPTS, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>BRAG International — Módulo Comercial &amp; Operação de Vendas</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --color-bg-primary: #09090b;
      --color-bg-elevated: #121216;
      --color-bg-card: #16161c;
      --color-text-primary: #ffffff;
      --color-text-secondary: #989898;
      --color-accent: #cf4520;
      --color-bruce: #d97706;
      --color-gabriel: #1d5bd6;
      --color-emerald: #10b981;
      --color-gold: #dfb858;
      --color-hot: #ef4444;
      --color-warm: #f59e0b;
      --color-cold: #3b82f6;
      --color-lost: #6b7280;
      --border-subtle: rgba(255, 255, 255, 0.10);
      --font-display: 'Barlow Condensed', sans-serif;
      --font-sans: 'Plus Jakarta Sans', sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
      --text-xs: 0.75rem;
      --text-sm: 0.875rem;
      --space-2: 0.5rem;
      --space-3: 0.75rem;
      --space-4: 1rem;
      --space-5: 1.5rem;
      --space-6: 2rem;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background-color: var(--color-bg-primary);
      color: var(--color-text-primary);
      font-family: var(--font-sans);
      padding: var(--space-5);
      line-height: 1.45;
    }}
    .wrap {{ max-width: 100%; padding: 0 1rem; margin: 0 auto; }}
    
    /* Responsive enlarged layout & mobile calling bar */
    .sales-workspace {{
      display: grid;
      grid-template-columns: minmax(0, 1.35fr) minmax(420px, 1fr);
      gap: 1.25rem;
      align-items: start;
    }}
    @media (max-width: 1200px) {{
      .sales-workspace {{ grid-template-columns: 1fr; }}
      .assistant-sidebar {{ position: static; max-height: none; }}
    }}
    @media (max-width: 768px) {{
      body {{ padding: 0.75rem 0.5rem 5.5rem 0.5rem; }}
      .wrap {{ padding: 0; }}
      .header {{ flex-direction: column; align-items: flex-start; }}
      .partner-tab {{ padding: 0.75rem; }}
      .partner-tab-title {{ font-size: 1.15rem; }}
      .toolbar {{ padding: 0.6rem; }}
      th, td {{ padding: 0.75rem 0.5rem; font-size: 0.88rem; }}
    }}
    
    /* Dedicated quick call buttons */
    .btn-call-direct {{
      background: #10b981;
      border: 1px solid #059669;
      color: #ffffff;
      padding: 0.45rem 0.75rem;
      font-size: 0.8rem;
      font-weight: 700;
      border-radius: 4px;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      transition: all 0.15s ease;
      white-space: nowrap;
    }}
    .btn-call-direct:hover {{
      background: #059669;
      color: #ffffff;
    }}
    .btn-wa-call {{
      background: #25d366;
      border: 1px solid #1ebe57;
      color: #09090b;
      padding: 0.45rem 0.75rem;
      font-size: 0.8rem;
      font-weight: 800;
      border-radius: 4px;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      transition: all 0.15s ease;
      white-space: nowrap;
    }}
    .btn-wa-call:hover {{
      background: #1ebe57;
      color: #ffffff;
    }}

    /* Floating Mobile Call Action Bar */
    .mobile-float-bar {{
      display: none;
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      background: #121217;
      border-top: 2px solid var(--color-gold);
      padding: 0.75rem 1rem;
      z-index: 9998;
      box-shadow: 0 -8px 24px rgba(0,0,0,0.7);
    }}
    .mobile-float-inner {{
      max-width: 48rem;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
    }}
    .mobile-float-leadinfo {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.85rem;
    }}
    .mobile-float-actions {{
      display: grid;
      grid-template-columns: 1.1fr 1.1fr 1.1fr 0.9fr;
      gap: 0.4rem;
    }}
    
    /* MOBILE NAVIGATION TABS (LISTA vs CO-PILOTO ASSISTANT) */
    .mobile-view-tabs {{
      display: none;
      margin-bottom: 0.75rem;
      border-bottom: 2px solid var(--border-subtle);
      background: #111116;
      padding: 4px;
      gap: 6px;
    }}
    .mobile-tab-btn {{
      flex: 1;
      padding: 0.7rem 0.5rem;
      background: #181820;
      color: #9ca3af;
      border: 1px solid var(--border-subtle);
      font-family: var(--font-display);
      font-size: 0.95rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
    }}
    .mobile-tab-btn.active {{
      background: var(--color-gold);
      color: #09090b;
      border-color: var(--color-gold);
    }}

    /* MOBILE CARDS VIEW (CARDS TOUCH-FIRST) */
    .mobile-cards-container {{
      display: none;
      flex-direction: column;
      gap: 0.75rem;
    }}
    .lead-mobile-card {{
      background: var(--color-bg-elevated);
      border: 1px solid var(--border-subtle);
      border-left: 4px solid var(--border-subtle);
      padding: 1rem;
      display: flex;
      flex-direction: column;
      gap: 0.65rem;
      position: relative;
    }}
    .lead-mobile-card.selected {{
      border-left-color: var(--color-gold) !important;
      background: rgba(223, 184, 88, 0.05);
    }}
    .lmc-top {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 0.5rem;
    }}
    .lmc-title {{
      font-family: var(--font-display);
      font-size: 1.15rem;
      font-weight: 700;
      letter-spacing: 0.04em;
      color: #ffffff;
      line-height: 1.25;
    }}
    .lmc-sub {{
      font-size: 0.78rem;
      color: var(--color-text-secondary);
      margin-top: 2px;
    }}
    .lmc-phone {{
      font-family: var(--font-mono);
      font-size: 1rem;
      font-weight: 700;
      color: #10b981;
      display: flex;
      align-items: center;
      gap: 6px;
    }}
    .lmc-actions {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.5rem;
      margin-top: 4px;
    }}
    .lmc-secondary-actions {{
      display: flex;
      gap: 0.4rem;
      flex-wrap: wrap;
      margin-top: 2px;
    }}

    @media (max-width: 900px) {{
      .mobile-float-bar {{ display: block; }}
      .mobile-view-tabs {{ display: flex; }}
      .leads-table-container {{ display: none; }}
      .mobile-cards-container {{ display: flex; }}
      .assistant-sidebar {{ display: none; }}
      .assistant-sidebar.mobile-active {{
        display: flex !important;
        position: static;
        max-height: none;
      }}
      .sales-workspace {{ display: block; }}
    }}
    header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      flex-wrap: wrap;
      gap: var(--space-4);
      padding-bottom: var(--space-4);
      border-bottom: 1px solid var(--border-subtle);
      margin-bottom: var(--space-4);
    }}
    .eyebrow {{
      font-family: var(--font-display);
      font-size: 0.88rem;
      color: var(--color-gold);
      letter-spacing: 0.28em;
      text-transform: uppercase;
      font-weight: 700;
    }}
    h1 {{
      font-family: var(--font-display);
      font-size: clamp(1.8rem, 3.2vw, 2.6rem);
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      margin-top: 4px;
    }}
    .sub {{ color: var(--color-text-secondary); font-size: var(--text-sm); margin-top: 4px; max-width: 60rem; }}
    .actions-top {{
      display: flex;
      gap: var(--space-2);
      flex-wrap: wrap;
    }}
    .btn-top {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 0.45rem 0.85rem;
      font-family: var(--font-sans);
      font-size: 0.8rem;
      font-weight: 600;
      background: var(--color-bg-elevated);
      border: 1px solid var(--border-subtle);
      color: var(--color-text-primary);
      text-decoration: none;
      cursor: pointer;
      transition: all 0.2s;
    }}
    .btn-top:hover {{
      border-color: rgba(255, 255, 255, 0.35);
      background: #18181f;
    }}
    .btn-top-gold {{
      background: rgba(223, 184, 88, 0.15);
      border-color: var(--color-gold);
      color: #f7f7ee;
    }}
    .btn-top-gold:hover {{ background: rgba(223, 184, 88, 0.25); }}

    /* PARTNER TABS */
    .partner-switcher {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: var(--space-3);
      margin-bottom: var(--space-4);
    }}
    .partner-tab {{
      background: var(--color-bg-elevated);
      border: 1px solid var(--border-subtle);
      padding: 1rem 1.25rem;
      cursor: pointer;
      text-align: left;
      transition: all 0.2s ease;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }}
    .partner-tab:hover {{ border-color: rgba(255, 255, 255, 0.28); }}
    .partner-tab.active-bruce {{
      border-color: #f59e0b;
      background: linear-gradient(135deg, rgba(245, 158, 11, 0.16), rgba(18, 18, 22, 0.95));
      box-shadow: 0 10px 24px rgba(245, 158, 11, 0.12);
    }}
    .partner-tab.active-gabriel {{
      border-color: var(--color-gabriel);
      background: linear-gradient(135deg, rgba(29, 91, 214, 0.18), rgba(18, 18, 22, 0.95));
      box-shadow: 0 10px 24px rgba(29, 91, 214, 0.12);
    }}
    .partner-tab.active-general {{
      border-color: var(--color-emerald);
      background: linear-gradient(135deg, rgba(16, 185, 129, 0.14), rgba(18, 18, 22, 0.95));
      box-shadow: 0 10px 24px rgba(16, 185, 129, 0.12);
    }}
    .partner-tab-kicker {{
      font-family: var(--font-display);
      font-size: 0.76rem;
      font-weight: 700;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--color-text-secondary);
    }}
    .partner-tab-title {{
      font-family: var(--font-display);
      font-size: 1.25rem;
      font-weight: 700;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      color: #ffffff;
    }}
    .partner-tab-meta {{
      display: flex;
      justify-content: space-between;
      font-size: var(--text-xs);
      font-family: var(--font-mono);
      color: var(--color-text-secondary);
      margin-top: 2px;
    }}

    /* KPI METRICS GRID */
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
      gap: var(--space-2);
      margin-bottom: var(--space-4);
    }}
    .kpi-card {{
      background: var(--color-bg-card);
      border: 1px solid var(--border-subtle);
      padding: 0.75rem 0.9rem;
      display: flex;
      flex-direction: column;
      gap: 2px;
    }}
    .kpi-card-title {{
      font-family: var(--font-display);
      font-size: 0.75rem;
      font-weight: 700;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--color-text-secondary);
    }}
    .kpi-card-value {{
      font-family: var(--font-mono);
      font-size: 1.35rem;
      font-weight: 700;
      color: #ffffff;
    }}
    .kpi-card-sub {{
      font-size: 0.7rem;
      color: var(--color-text-secondary);
    }}

    /* WORKSPACE QUICK FILTERS (ATENDEU / INTERESSADO / NÃO ATENDEU / RETOMADA) */
    .outcome-pills {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
      margin-bottom: var(--space-3);
      padding: 0.65rem 0.85rem;
      background: #111116;
      border: 1px solid var(--border-subtle);
      align-items: center;
    }}
    .outcome-pill-btn {{
      background: #1a1a22;
      border: 1px solid rgba(255, 255, 255, 0.12);
      color: #e5e7eb;
      padding: 0.35rem 0.75rem;
      font-size: 0.78rem;
      font-family: var(--font-sans);
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s ease;
    }}
    .outcome-pill-btn:hover {{ border-color: rgba(255, 255, 255, 0.35); }}
    .outcome-pill-btn.active {{
      background: #ffffff;
      color: #09090b;
      font-weight: 700;
      border-color: #ffffff;
    }}
    .outcome-pill-btn.pill-retry {{
      border-color: #f59e0b;
      color: #fbbf24;
    }}
    .outcome-pill-btn.pill-retry.active {{
      background: #f59e0b;
      color: #09090b;
    }}

    /* TOOLBAR FILTERS */
    .toolbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: var(--space-3);
      background: var(--color-bg-elevated);
      border: 1px solid var(--border-subtle);
      padding: 0.75rem 1rem;
      margin-bottom: var(--space-4);
    }}
    .search-input {{
      background: #09090b;
      border: 1px solid var(--border-subtle);
      color: #ffffff;
      padding: 0.45rem 0.85rem;
      font-size: var(--text-sm);
      min-width: 240px;
      outline: none;
      font-family: var(--font-sans);
    }}
    .search-input:focus {{ border-color: var(--color-gold); }}
    .select-filter {{
      background: #09090b;
      border: 1px solid var(--border-subtle);
      color: #ffffff;
      padding: 0.45rem 0.85rem;
      font-size: var(--text-sm);
      font-family: var(--font-sans);
      outline: none;
    }}

    /* WORKSPACE SPLIT: TABLE (LEFT) + ASSISTANT & INSTAGRAM (RIGHT) */
    .sales-workspace {{
      display: grid;
      grid-template-columns: minmax(0, 1.45fr) minmax(360px, 1fr);
      gap: var(--space-4);
      align-items: start;
    }}
    @media (max-width: 1080px) {{
      .sales-workspace {{ grid-template-columns: 1fr; }}
    }}

    /* LEADS TABLE */
    .leads-table-container {{
      background: var(--color-bg-elevated);
      border: 1px solid var(--border-subtle);
      overflow-x: auto;
      max-height: 78vh;
      overflow-y: auto;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
    }}
    th {{
      text-align: left;
      padding: 0.75rem 0.85rem;
      font-family: var(--font-display);
      font-size: 0.78rem;
      font-weight: 700;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: var(--color-text-secondary);
      border-bottom: 1px solid var(--border-subtle);
      background: #0d0d10;
      position: sticky;
      top: 0;
      z-index: 10;
    }}
    td {{
      padding: 0.65rem 0.85rem;
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
      font-size: var(--text-sm);
      vertical-align: middle;
    }}
    tr:hover td {{ background: rgba(255, 255, 255, 0.02); }}
    tr.selected-row td {{
      background: rgba(223, 184, 88, 0.08) !important;
      border-left: 3px solid var(--color-gold);
    }}
    .tabular {{ font-family: var(--font-mono); }}

    /* BADGES */
    .badge-hot {{ background: rgba(239, 68, 68, 0.18); border: 1px solid rgba(239, 68, 68, 0.5); color: #f87171; padding: 2px 7px; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; font-family: var(--font-mono); }}
    .badge-warm {{ background: rgba(245, 158, 11, 0.18); border: 1px solid rgba(245, 158, 11, 0.5); color: #fbbf24; padding: 2px 7px; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; font-family: var(--font-mono); }}
    .badge-cold {{ background: rgba(59, 130, 246, 0.18); border: 1px solid rgba(59, 130, 246, 0.5); color: #60a5fa; padding: 2px 7px; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; font-family: var(--font-mono); }}
    .badge-lost {{ background: rgba(107, 114, 128, 0.18); border: 1px solid rgba(107, 114, 128, 0.5); color: #9ca3af; padding: 2px 7px; font-size: 0.7rem; font-weight: 700; text-transform: uppercase; font-family: var(--font-mono); }}
    .badge-prio {{ font-family: var(--font-mono); font-size: 0.7rem; font-weight: 700; padding: 2px 6px; }}
    .badge-prio-a {{ background: rgba(16, 185, 129, 0.18); border: 1px solid rgba(16, 185, 129, 0.45); color: #34d399; }}
    .badge-prio-b {{ background: rgba(59, 130, 246, 0.15); border: 1px solid rgba(59, 130, 246, 0.35); color: #93c5fd; }}

    /* ASSISTANT SIDEBAR */
    .assistant-sidebar {{
      background: var(--color-bg-elevated);
      border: 1px solid var(--border-subtle);
      padding: 1.25rem;
      position: sticky;
      top: 1rem;
      max-height: 85vh;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 1rem;
    }}
    .assistant-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid var(--border-subtle);
      padding-bottom: 0.75rem;
    }}
    .assistant-title {{
      font-family: var(--font-display);
      font-size: 1.25rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: #ffffff;
    }}

    /* INSTAGRAM PREVIEW BOX */
    .insta-briefing-box {{
      background: linear-gradient(135deg, rgba(131, 58, 180, 0.12), rgba(225, 48, 108, 0.12), rgba(253, 29, 29, 0.12));
      border: 1px solid rgba(225, 48, 108, 0.35);
      padding: 0.85rem;
      border-radius: 4px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .insta-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .insta-handle {{
      font-family: var(--font-mono);
      font-size: 0.88rem;
      font-weight: 700;
      color: #f43f5e;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }}
    .insta-handle:hover {{ text-decoration: underline; }}
    .insta-link-btn {{
      background: rgba(225, 48, 108, 0.2);
      border: 1px solid rgba(225, 48, 108, 0.5);
      color: #ffffff;
      padding: 0.25rem 0.6rem;
      font-size: 0.72rem;
      font-family: var(--font-sans);
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      text-decoration: none;
      transition: all 0.2s;
    }}
    .insta-link-btn:hover {{
      background: rgba(225, 48, 108, 0.4);
    }}
    .insta-intel-note {{
      font-size: 0.76rem;
      color: #e5e7eb;
      line-height: 1.4;
      background: rgba(0, 0, 0, 0.3);
      padding: 6px 8px;
      border-radius: 2px;
      border-left: 2px solid #e1306c;
    }}

    /* INTEL GRID */
    .intel-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.6rem;
      background: #09090b;
      padding: 0.85rem;
      border: 1px solid var(--border-subtle);
    }}
    .intel-item {{
      display: flex;
      flex-direction: column;
      gap: 2px;
    }}
    .intel-label {{
      font-family: var(--font-mono);
      font-size: 0.68rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--color-text-secondary);
    }}
    .intel-value {{
      font-size: 0.84rem;
      font-weight: 600;
      color: #ffffff;
      word-break: break-word;
    }}

    /* SCRIPT BOX */
    .script-box {{
      background: #09090b;
      border: 1px solid var(--border-subtle);
      padding: 0.85rem;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .script-select {{
      background: #141418;
      border: 1px solid var(--border-subtle);
      color: var(--color-gold);
      font-family: var(--font-display);
      font-size: 0.95rem;
      font-weight: 700;
      padding: 0.4rem;
      outline: none;
    }}
    .script-text {{
      background: #000000;
      border: 1px solid rgba(255, 255, 255, 0.05);
      padding: 0.75rem;
      font-family: var(--font-mono);
      font-size: 0.78rem;
      line-height: 1.5;
      color: #e5e7eb;
      white-space: pre-wrap;
      max-height: 140px;
      overflow-y: auto;
    }}

    /* ACTION BUTTONS */
    .action-btn-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
    }}
    .btn-action {{
      padding: 0.55rem 0.75rem;
      font-family: var(--font-sans);
      font-size: 0.78rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      border: 1px solid var(--border-subtle);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      text-decoration: none;
      transition: all 0.15s ease;
      color: #ffffff;
      background: #17171c;
    }}
    .btn-action:hover {{ border-color: rgba(255, 255, 255, 0.4); }}
    .btn-call {{ background: #10b981; border-color: #10b981; color: #ffffff; }}
    .btn-call:hover {{ background: #059669; }}
    .btn-demo {{ background: #ffffff; border-color: #ffffff; color: #09090b; }}
    .btn-demo:hover {{ opacity: 0.9; }}
    .btn-wa {{ background: #25d366; border-color: #25d366; color: #09090b; }}
    .btn-wa:hover {{ background: #1ebe57; color: #ffffff; }}
    .btn-hot {{ background: rgba(239, 68, 68, 0.2); border-color: #ef4444; color: #fca5a5; }}
    .btn-deal {{ background: rgba(223, 184, 88, 0.2); border-color: var(--color-gold); color: #fef08a; }}
    .btn-lost {{ background: rgba(107, 114, 128, 0.2); border-color: #6b7280; color: #d1d5db; }}

    /* LOG MODAL */
    .modal-backdrop {{
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.85);
      display: none;
      place-items: center;
      padding: 1rem;
      z-index: 9999;
    }}
    .modal-backdrop.open {{ display: grid; }}
    .modal-box {{
      background: #141418;
      border: 1px solid var(--border-subtle);
      max-width: 42rem;
      width: 100%;
      padding: 1.5rem;
    }}
    .form-group {{
      display: flex;
      flex-direction: column;
      gap: 4px;
      margin-bottom: 0.85rem;
    }}
    .form-label {{
      font-family: var(--font-mono);
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--color-text-secondary);
    }}
    .form-control {{
      background: #09090b;
      border: 1px solid var(--border-subtle);
      color: #ffffff;
      padding: 0.55rem;
      font-size: 0.85rem;
      outline: none;
      font-family: var(--font-sans);
    }}
  
    /* === CRM VISUAL ORGANIZATION & KANBAN STYLES === */
    .view-switcher-bar {{
      display: flex;
      align-items: center;
      gap: 6px;
      background: #0d0d12;
      border: 1px solid var(--border-subtle);
      padding: 4px;
      border-radius: 4px;
    }}
    .view-btn {{
      background: transparent;
      border: 1px solid transparent;
      color: var(--color-text-secondary);
      font-family: var(--font-display);
      font-size: 0.82rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      padding: 0.4rem 0.85rem;
      border-radius: 3px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s ease;
    }}
    .view-btn:hover {{
      color: #ffffff;
      background: rgba(255, 255, 255, 0.05);
    }}
    .view-btn.active {{
      background: #ffffff;
      color: #09090b;
      font-weight: 800;
      border-color: #ffffff;
    }}

    /* KANBAN BOARD */
    .kanban-board-container {{
      display: none;
      width: 100%;
      overflow-x: auto;
      padding-bottom: 1.5rem;
      margin-bottom: 1.5rem;
    }}
    .kanban-columns {{
      display: flex;
      gap: 1rem;
      align-items: flex-start;
      min-width: 1350px;
    }}
    .kanban-col {{
      flex: 1;
      min-width: 260px;
      max-width: 310px;
      background: #111116;
      border: 1px solid var(--border-subtle);
      border-radius: 6px;
      display: flex;
      flex-direction: column;
      max-height: 82vh;
    }}
    .kanban-col-header {{
      padding: 0.85rem 1rem;
      border-bottom: 1px solid var(--border-subtle);
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: #16161c;
      border-top-left-radius: 5px;
      border-top-right-radius: 5px;
    }}
    .kanban-col-title {{
      font-family: var(--font-display);
      font-size: 0.92rem;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      display: flex;
      align-items: center;
      gap: 6px;
    }}
    .kanban-col-count {{
      background: rgba(255, 255, 255, 0.1);
      color: #ffffff;
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      padding: 2px 7px;
      border-radius: 10px;
    }}
    .kanban-col-cards {{
      padding: 0.75rem;
      display: flex;
      flex-direction: column;
      gap: 0.65rem;
      overflow-y: auto;
      flex: 1;
    }}
    .kanban-card {{
      background: #16161c;
      border: 1px solid rgba(255, 255, 255, 0.07);
      border-radius: 4px;
      padding: 0.85rem;
      cursor: pointer;
      transition: all 0.15s ease;
      position: relative;
    }}
    .kanban-card:hover {{
      border-color: rgba(223, 184, 88, 0.5);
      background: #1b1b22;
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
    }}
    .kanban-card.selected {{
      border-color: var(--color-gold);
      background: rgba(223, 184, 88, 0.06);
      box-shadow: 0 0 0 1px var(--color-gold);
    }}
    .kanban-card-top {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 6px;
    }}
    .kanban-card-title {{
      font-family: var(--font-display);
      font-size: 1rem;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.25;
      margin-bottom: 3px;
    }}
    .kanban-card-sub {{
      font-size: 0.72rem;
      color: var(--color-text-secondary);
      margin-bottom: 8px;
    }}
    .kanban-card-phone {{
      font-family: var(--font-mono);
      font-size: 0.85rem;
      font-weight: 700;
      color: #10b981;
      margin-bottom: 8px;
    }}
    .kanban-card-footer {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-top: 6px;
      border-top: 1px solid rgba(255, 255, 255, 0.05);
      font-size: 0.72rem;
    }}

    /* SEGMENT PILLS BAR */
    .segment-filter-bar {{
      display: flex;
      align-items: center;
      gap: 6px;
      overflow-x: auto;
      padding: 6px 0;
      margin-bottom: 0.75rem;
    }}
    .seg-pill-btn {{
      background: #121217;
      border: 1px solid rgba(255, 255, 255, 0.09);
      color: #9ca3af;
      font-family: var(--font-display);
      font-size: 0.78rem;
      font-weight: 700;
      letter-spacing: 0.05em;
      text-transform: uppercase;
      padding: 0.35rem 0.75rem;
      border-radius: 4px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s ease;
    }}
    .seg-pill-btn:hover {{
      background: #181822;
      color: #ffffff;
      border-color: rgba(255, 255, 255, 0.2);
    }}
    .seg-pill-btn.active {{
      background: rgba(223, 184, 88, 0.15);
      border-color: var(--color-gold);
      color: var(--color-gold);
      font-weight: 800;
    }}

</style>
</head>
<body>
  <div class="wrap">
    <header>
      <div>
        <div class="eyebrow">BRAG INTERNATIONAL · SALES OPERATION MODULE · BASE INTEGRADA</div>
        <h1>Módulo Comercial &amp; Operação de Vendas</h1>
        <p class="sub">Distribuição balanceada de <strong>todas as 458 demonstrações na esteira de abordagem</strong> (229 Bruce / 229 Gabriel). Inteligência de Instagram integrada para briefing pré-ligação, controle de retomadas para 100% de cobertura e anotação obrigatória de respostas.</p>
      </div>
      <div class="actions-top">
        <a href="/demos/sales_distribution_400.json" download class="btn-top btn-top-gold">
          📥 Baixar Distribuição JSON (458)
        </a>
        <a href="/demos/" class="btn-top">
          ⚡ Ver Todas as 458 Demos
        </a>
        <a href="/demos/crm.html" class="btn-top" style="border-color:var(--color-emerald);background:rgba(16,185,129,0.18);">
          📱 Base CRM (WhatsApp)
        </a>
        <button type="button" class="btn-top" style="border-color:#f59e0b;background:rgba(245,158,11,0.18);color:#fbbf24;font-weight:700;" onclick="openAgendaModal()">
          📅 Abrir Agenda de Reuniões (<span id="topAgendaCount">0</span>)
        </button>
        <button type="button" class="btn-top" onclick="triggerRedistribute()">
          🔄 Re-sincronizar Distribuição
        </button>
      </div>
    </header>

    <!-- 1. VENDOR / GENERAL SWITCHER -->
    <div class="partner-switcher" role="tablist">
      <button type="button" id="tabBtnBruce" class="partner-tab active-bruce" onclick="setVendorView('bruce')">
        <span class="partner-tab-kicker">CARTEIRA COMERCIAL BRUCE</span>
        <span class="partner-tab-title">Painel Bruce (229 Leads)</span>
        <div class="partner-tab-meta">
          <span id="bruceMetaCalls">0 ligações realizadas</span>
          <span style="color:#fbbf24;">Meta: 229/229</span>
        </div>
      </button>

      <button type="button" id="tabBtnGabriel" class="partner-tab" onclick="setVendorView('gabriel')">
        <span class="partner-tab-kicker">CARTEIRA COMERCIAL GABRIEL</span>
        <span class="partner-tab-title">Painel Gabriel (229 Leads)</span>
        <div class="partner-tab-meta">
          <span id="gabrielMetaCalls">0 ligações realizadas</span>
          <span style="color:#93c5fd;">Meta: 229/229</span>
        </div>
      </button>

      <button type="button" id="tabBtnInstagram" class="partner-tab" onclick="setVendorView('instagram')" style="border-color:rgba(225,48,108,0.4);">
        <span class="partner-tab-kicker" style="color:#f43f5e;">OUTREACH VIA DIRECT</span>
        <span class="partner-tab-title">📸 Fila Instagram (<span id="igTabCount">0</span>)</span>
        <div class="partner-tab-meta">
          <span id="igMetaCalls">Sem WhatsApp · Abordar no IG</span>
          <span style="color:#f43f5e;">Direct + Demo</span>
        </div>
      </button>

      <button type="button" id="tabBtnGeneral" class="partner-tab" onclick="setVendorView('general')">
        <span class="partner-tab-kicker">PAINEL GERAL DO ADMINISTRADOR</span>
        <span class="partner-tab-title">Visão Consolidada (458 Demos)</span>
        <div class="partner-tab-meta">
          <span id="generalMetaSummary">Comparativo Bruce vs Gabriel</span>
          <span style="color:#10b981;">Meta Total: 458</span>
        </div>
      </button>
    </div>

    <!-- 2. KPI METRICS -->
    <div class="kpi-grid">
      <div class="kpi-card">
        <span class="kpi-card-title">Leads Atribuídos</span>
        <span class="kpi-card-value" id="kpiTotalLeads">229</span>
        <span class="kpi-card-sub" id="kpiSubOwner">Carteira ativa</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Ligações Realizadas</span>
        <span class="kpi-card-value" id="kpiCallsMade" style="color:#38bdf8;">0</span>
        <span class="kpi-card-sub">Tentativas totais</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Atendidas</span>
        <span class="kpi-card-value" id="kpiCallsAnswered" style="color:#34d399;">0</span>
        <span class="kpi-card-sub">Contato efetivo</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Não Atendeu (Retomar)</span>
        <span class="kpi-card-value" id="kpiNoAnswer" style="color:#fbbf24;">0</span>
        <span class="kpi-card-sub">Fila de recall</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Decisores</span>
        <span class="kpi-card-value" id="kpiDecisors" style="color:#fbbf24;">0</span>
        <span class="kpi-card-sub">Sócios/Diretores</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Interessados (Qualif.)</span>
        <span class="kpi-card-value" id="kpiInterested" style="color:#f472b6;">0</span>
        <span class="kpi-card-sub">Avanço comercial</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Propostas Enviadas</span>
        <span class="kpi-card-value" id="kpiProposals" style="color:#60a5fa;">0</span>
        <span class="kpi-card-sub">Em alinhamento</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Vendas Fechadas</span>
        <span class="kpi-card-value" id="kpiDealsClosed" style="color:#4ade80;">0</span>
        <span class="kpi-card-sub">Contratos fechados</span>
      </div>
      <div class="kpi-card" style="border-color:rgba(223,184,88,0.3);background:linear-gradient(135deg, rgba(223,184,88,0.12), rgba(22,22,28,0.95));">
        <span class="kpi-card-title" style="color:var(--color-gold);">Potencial a R$ 1,5k/lead</span>
        <span class="kpi-card-value" id="kpiRevenuePotential" style="color:var(--color-gold);">R$ 343.500</span>
        <span class="kpi-card-sub" id="kpiSubPotential">229 leads x R$ 1.500</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Faturamento</span>
        <span class="kpi-card-value" id="kpiRevenue" style="color:var(--color-emerald);">R$ 0</span>
        <span class="kpi-card-sub">Receita realizada</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Conversão</span>
        <span class="kpi-card-value" id="kpiConversion">0.0%</span>
        <span class="kpi-card-sub">Vendas / Chamadas</span>
      </div>
      <div class="kpi-card">
        <span class="kpi-card-title">Próximos Agendados</span>
        <span class="kpi-card-value" id="kpiCallbacks" style="color:#facc15;">0</span>
        <span class="kpi-card-sub">Retornos marcados</span>
      </div>
    </div>

    <!-- 3. RELATÓRIOS & ATALHOS RÁPIDOS DE RETOMADA DE LIGAÇÃO -->
    <div class="outcome-pills">
      <span style="font-family:var(--font-display);font-size:0.82rem;font-weight:700;letter-spacing:0.12em;text-transform:uppercase;color:var(--color-gold);margin-right:6px;">
        FILTRO POR RESPOSTA DA LIGAÇÃO:
      </span>
      <button type="button" class="outcome-pill-btn active" id="pillAll" onclick="setOutcomeFilter('all')">
        Todos os Leads (<span id="countPillAll">458</span>)
      </button>
      <button type="button" class="outcome-pill-btn" id="pillPending" onclick="setOutcomeFilter('pending')">
        ⏳ Ainda Não Abordados (<span id="countPillPending">0</span>)
      </button>
      <button type="button" class="outcome-pill-btn" id="pillAnswered" onclick="setOutcomeFilter('answered')">
        📞 Cliente Que Atendeu (<span id="countPillAnswered">0</span>)
      </button>
      <button type="button" class="outcome-pill-btn" id="pillInterested" onclick="setOutcomeFilter('interested')">
        🔥 Demonstrou Interesse (<span id="countPillInterested">0</span>)
      </button>
      <button type="button" class="outcome-pill-btn" style="border-color:#ea580c;color:#fdba74;" id="pillMeeting" onclick="setOutcomeFilter('meeting')">
        📅 Reuniões Agendadas (<span id="countPillMeeting">0</span>)
      </button>
      <button type="button" class="outcome-pill-btn pill-retry" id="pillNoAnswer" onclick="setOutcomeFilter('no_answer')">
        🔄 Não Atendeu · Retomar Ligação (<span id="countPillNoAnswer">0</span>)
      </button>
      <button type="button" class="outcome-pill-btn" id="pillDeal" onclick="setOutcomeFilter('deal')">
        🤝 Vendas Fechadas (<span id="countPillDeal">0</span>)
      </button>
      <button type="button" class="outcome-pill-btn" style="border-color:#ef4444;color:#fca5a5;" id="pillLost" onclick="setOutcomeFilter('lost')">
        ⛔ Perdidos / Desqualificados (<span id="countPillLost">0</span>)
      </button>
    </div>

    <!-- 4. SIMULAÇÃO DE RECEITA POTENCIAL (TICKET MÉDIO R$ 1.500) -->
    <div style="background:#111116;border:1px solid rgba(223,184,88,0.25);padding:0.9rem 1.25rem;margin-bottom:var(--space-4);border-radius:4px;">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:8px;">
        <div>
          <span style="font-family:var(--font-display);font-size:0.85rem;font-weight:700;letter-spacing:0.16em;text-transform:uppercase;color:var(--color-gold);">
            💰 PROJEÇÃO DE RECEITA DA CARTEIRA · TICKET MÉDIO R$ 1.500 / CLIENTE
          </span>
          <div style="font-size:0.78rem;color:var(--color-text-secondary);margin-top:2px;">
            Simulação de faturamento por taxa de conversão sobre <strong id="simBaseCount" style="color:#ffffff;">458</strong> leads com demos prontas para venda:
          </div>
        </div>
        <div style="text-align:right;">
          <span style="font-size:0.75rem;color:var(--color-text-secondary);text-transform:uppercase;font-family:var(--font-mono);">Potencial Máximo (100%):</span>
          <div style="font-family:var(--font-mono);font-size:1.35rem;font-weight:700;color:var(--color-gold);" id="simMaxRevenue">R$ 687.000,00</div>
        </div>
      </div>

      <div style="display:grid;grid-template-columns:repeat(auto-fit, minmax(130px, 1fr));gap:0.5rem;margin-top:8px;">
        <div style="background:#09090b;border:1px solid rgba(255,255,255,0.08);padding:0.6rem;text-align:center;">
          <div style="font-size:0.7rem;color:var(--color-text-secondary);font-family:var(--font-mono);">CONVERSÃO 5%</div>
          <div style="font-family:var(--font-mono);font-size:0.95rem;font-weight:700;color:#38bdf8;margin:2px 0;" id="simP5">R$ 34.500</div>
          <div style="font-size:0.68rem;color:#9ca3af;" id="simClients5">~23 clientes</div>
        </div>
        <div style="background:#09090b;border:1px solid rgba(255,255,255,0.08);padding:0.6rem;text-align:center;">
          <div style="font-size:0.7rem;color:var(--color-text-secondary);font-family:var(--font-mono);">CONVERSÃO 10%</div>
          <div style="font-family:var(--font-mono);font-size:0.95rem;font-weight:700;color:#34d399;margin:2px 0;" id="simP10">R$ 69.000</div>
          <div style="font-size:0.68rem;color:#9ca3af;" id="simClients10">~46 clientes</div>
        </div>
        <div style="background:#09090b;border:1px solid rgba(255,255,255,0.08);padding:0.6rem;text-align:center;">
          <div style="font-size:0.7rem;color:var(--color-text-secondary);font-family:var(--font-mono);">CONVERSÃO 15%</div>
          <div style="font-family:var(--font-mono);font-size:0.95rem;font-weight:700;color:#facc15;margin:2px 0;" id="simP15">R$ 103.500</div>
          <div style="font-size:0.68rem;color:#9ca3af;" id="simClients15">~69 clientes</div>
        </div>
        <div style="background:#09090b;border:1px solid rgba(255,255,255,0.08);padding:0.6rem;text-align:center;">
          <div style="font-size:0.7rem;color:var(--color-text-secondary);font-family:var(--font-mono);">CONVERSÃO 20%</div>
          <div style="font-family:var(--font-mono);font-size:0.95rem;font-weight:700;color:#f472b6;margin:2px 0;" id="simP20">R$ 137.400</div>
          <div style="font-size:0.68rem;color:#9ca3af;" id="simClients20">~92 clientes</div>
        </div>
        <div style="background:#09090b;border:1px solid rgba(223,184,88,0.4);background:rgba(223,184,88,0.08);padding:0.6rem;text-align:center;">
          <div style="font-size:0.7rem;color:var(--color-gold);font-family:var(--font-mono);font-weight:700;">CONVERSÃO 30%</div>
          <div style="font-family:var(--font-mono);font-size:1.05rem;font-weight:800;color:var(--color-gold);margin:2px 0;" id="simP30">R$ 206.100</div>
          <div style="font-size:0.68rem;color:#fef08a;" id="simClients30">~137 clientes</div>
        </div>
      </div>
    </div>

    <!-- 4. TOOLBAR & ADVANCED CRM CONTROLS -->
    <!-- FILTROS POR SEGMENTO / NICHO (ORGANIZAÇÃO DE CARTEIRA) -->
    <div class="segment-filter-bar">
      <span style="font-family:var(--font-display);font-size:0.8rem;font-weight:800;letter-spacing:0.12em;text-transform:uppercase;color:var(--color-gold);margin-right:4px;">
        🎯 NICHO:
      </span>
      <button type="button" class="seg-pill-btn active" id="segAll" onclick="setSegmentFilter('all')">
        Todos os Nichos
      </button>
      <button type="button" class="seg-pill-btn" id="segNautica" onclick="setSegmentFilter('nautica')">
        ⚓ Náutica & Lanchas (<span id="countSegNautica">0</span>)
      </button>
      <button type="button" class="seg-pill-btn" id="segMultimarcas" onclick="setSegmentFilter('multimarcas')">
        🚗 Multimarcas & Revendas (<span id="countSegMultimarcas">0</span>)
      </button>
      <button type="button" class="seg-pill-btn" id="segSupercars" onclick="setSegmentFilter('supercars')">
        🏎️ Superesportivos & Luxo (<span id="countSegSupercars">0</span>)
      </button>
      <button type="button" class="seg-pill-btn" id="segBlindados" onclick="setSegmentFilter('blindados')">
        🛡️ Blindados Premium (<span id="countSegBlindados">0</span>)
      </button>
    </div>

    <!-- MAIN TOOLBAR: BUSCA, FILTROS, ORDENAÇÃO E CHAVEADOR DE VISÃO -->
    <div class="toolbar">
      <div style="display:flex;align-items:center;gap:0.75rem;flex-wrap:wrap;flex:1;">
        <input type="search" id="salesSearch" class="search-input" placeholder="Buscar por empresa, telefone, @instagram, cidade, anotação..." oninput="applyFilters()" style="min-width:280px;" />
        
        <select id="filterPriority" class="select-filter" onchange="applyFilters()">
          <option value="all">Todas as Prioridades (A &amp; B)</option>
          <option value="A">Prioridade A (Alta)</option>
          <option value="B">Prioridade B (Média)</option>
        </select>
        
        <select id="filterClassification" class="select-filter" onchange="applyFilters()">
          <option value="all">Todas as Classificações</option>
          <option value="HOT">🔥 HOT (Interessado / Decisor)</option>
          <option value="WARM">⚡ WARM (Potencial / Abertura)</option>
          <option value="COLD">❄️ COLD (Ainda não abordado)</option>
          <option value="LOST">⛔ LOST (Sem perfil / Recusado)</option>
        </select>
        
        <select id="filterStage" class="select-filter" onchange="applyFilters()">
          <option value="all">Todas as Etapas do Funil</option>
          <option value="novo_lead">1. Novo Lead</option>
          <option value="primeira_ligacao">2. Primeira Ligação</option>
          <option value="decisor">3. Falar com Decisor</option>
          <option value="apresentacao_demo">4. Apresentação da Demo</option>
          <option value="qualificacao">5. Cliente Interessado</option>
          <option value="reuniao_agendada">📅 Reunião Agendada</option>
          <option value="proposta">6. Proposta Enviada</option>
          <option value="negociacao">7. Em Negociação</option>
          <option value="fechamento">8. Venda Fechada</option>
          <option value="perdido">9. Perdido / Recusado</option>
        </select>

        <select id="filterSort" class="select-filter" onchange="applyFilters()">
          <option value="rank_asc">Ordenar: Sequência Oficial (Rank)</option>
          <option value="score_desc">Ordenar: Maior Score ICP</option>
          <option value="recent_interaction">Ordenar: Última Interação</option>
          <option value="name_asc">Ordenar: Nome A-Z</option>
        </select>
      </div>

      <div style="display:flex;align-items:center;gap:12px;margin-left:auto;">
        <div style="font-family:var(--font-mono);font-size:var(--text-xs);color:var(--color-text-secondary);white-space:nowrap;">
          Mostrando <strong id="filterCount" style="color:#ffffff;">0</strong> leads
        </div>

        <!-- CONTROLE DE VISUALIZAÇÃO: TABELA vs KANBAN -->
        <div class="view-switcher-bar">
          <button type="button" class="view-btn active" id="btnViewTable" onclick="switchMainView('table')">
            📑 Tabela
          </button>
          <button type="button" class="view-btn" id="btnViewKanban" onclick="switchMainView('kanban')">
            📊 Funil Kanban
          </button>
        </div>
      </div>
    </div>

    <!-- 5. WORKSPACE: LEADS TABLE (LEFT) + ASSISTANT (RIGHT) -->
    <!-- VISÃO KANBAN DO FUNIL (ORGANIZAÇÃO VISUAL COMPLETA) -->
    <div class="kanban-board-container" id="kanbanBoardContainer">
      <div class="kanban-columns">
        <!-- COL 1: NOVOS LEADS -->
        <div class="kanban-col" style="border-top:3px solid #60a5fa;">
          <div class="kanban-col-header">
            <span class="kanban-col-title" style="color:#60a5fa;">⏳ 1. Novos / Fila</span>
            <span class="kanban-col-count" id="kCountNew">0</span>
          </div>
          <div class="kanban-col-cards" id="kColNew"></div>
        </div>

        <!-- COL 2: LIGAÇÃO FEITA / RETOMAR -->
        <div class="kanban-col" style="border-top:3px solid #f59e0b;">
          <div class="kanban-col-header">
            <span class="kanban-col-title" style="color:#fbbf24;">📞 2. Em Abordagem</span>
            <span class="kanban-col-count" id="kCountApproached">0</span>
          </div>
          <div class="kanban-col-cards" id="kColApproached"></div>
        </div>

        <!-- COL 3: DEMO APRESENTADA / INTERESSADO -->
        <div class="kanban-col" style="border-top:3px solid #f87171;">
          <div class="kanban-col-header">
            <span class="kanban-col-title" style="color:#f87171;">🔥 3. Interessado</span>
            <span class="kanban-col-count" id="kCountInterested">0</span>
          </div>
          <div class="kanban-col-cards" id="kColInterested"></div>
        </div>

        <!-- COL 4: REUNIÃO AGENDADA -->
        <div class="kanban-col" style="border-top:3px solid #ea580c;">
          <div class="kanban-col-header">
            <span class="kanban-col-title" style="color:#fdba74;">📅 4. Reunião Marcada</span>
            <span class="kanban-col-count" id="kCountMeeting">0</span>
          </div>
          <div class="kanban-col-cards" id="kColMeeting"></div>
        </div>

        <!-- COL 5: NEGOCIAÇÃO / FECHAMENTO -->
        <div class="kanban-col" style="border-top:3px solid #10b981;">
          <div class="kanban-col-header">
            <span class="kanban-col-title" style="color:#34d399;">🤝 5. Venda Fechada</span>
            <span class="kanban-col-count" id="kCountWon">0</span>
          </div>
          <div class="kanban-col-cards" id="kColWon"></div>
        </div>

        <!-- COL 6: PERDIDO / DESQUALIFICADO -->
        <div class="kanban-col" style="border-top:3px solid #6b7280;">
          <div class="kanban-col-header">
            <span class="kanban-col-title" style="color:#9ca3af;">⛔ 6. Perdido / Recusado</span>
            <span class="kanban-col-count" id="kCountLost">0</span>
          </div>
          <div class="kanban-col-cards" id="kColLost"></div>
        </div>
      </div>
    </div>

    <div class="sales-workspace">
      <!-- LEADS TABLE -->
      <div class="leads-table-container">
        <table>
          <thead>
            <tr>
              <th>#</th>
              <th>Vendedor</th>
              <th>Empresa &amp; Segmento</th>
              <th>Instagram Oficial</th>
              <th>Telefone / WhatsApp</th>
              <th>Cidade/UF</th>
              <th>Score ICP</th>
              <th>Status Ligação</th>
              <th>Ação</th>
            </tr>
          </thead>
          <tbody id="salesTableBody"></tbody>
        </table>
      </div>

      <!-- MOBILE CARDS CONTAINER (TOUCH-FIRST LIST VIEW) -->
      <div class="mobile-cards-container" id="mobileCardsContainer"></div>

      <!-- BRAG SALES ASSISTANT (SIDEBAR) -->
      <aside class="assistant-sidebar">
        <div class="assistant-header">
          <div>
            <div class="eyebrow" style="font-size:0.75rem;">CO-PILOTO DE CONVERSÃO</div>
            <div class="assistant-title">BRAG SALES ASSISTANT</div>
          </div>
          <span id="sideClassificationBadge" class="badge-cold">COLD</span>
        </div>

        <!-- INSTAGRAM BRIEFING CARD (ENTENDER ANTES DE ENTRAR EM CONTATO) -->
        <div class="insta-briefing-box">
          <div class="insta-header">
            <span style="font-family:var(--font-display);font-size:0.78rem;font-weight:700;letter-spacing:0.12em;text-transform:uppercase;color:#fca5a5;">
              📸 BRIEFING DO INSTAGRAM:
            </span>
            <a id="sideInstagramBtn" href="#" target="_blank" rel="noopener" class="insta-link-btn">
              Abrir Perfil ↗
            </a>
          </div>
          <div style="display:flex;align-items:center;gap:6px;margin:2px 0;">
            <a id="sideInstagramHandle" href="#" target="_blank" rel="noopener" class="insta-handle">
              @carregando
            </a>
          </div>
          <div class="insta-intel-note" id="sideInstagramNote">
            Consulte as postagens recentes, bio e estilo do cliente no Instagram antes de discar para conectar o script à realidade da loja.
          </div>
        </div>

        <!-- LEAD INTELLIGENCE SUMMARY -->
        <div class="intel-grid">
          <div class="intel-item">
            <span class="intel-label">Empresa</span>
            <span class="intel-value" id="sideCompanyName">Selecione um lead</span>
          </div>
          <div class="intel-item">
            <span class="intel-label">Decisor / Contato</span>
            <span class="intel-value" id="sideContactName">-</span>
          </div>
          <div class="intel-item">
            <span class="intel-label">Segmento</span>
            <span class="intel-value" id="sideSegment">-</span>
          </div>
          <div class="intel-item">
            <span class="intel-label">Telefone Direto</span>
            <span class="intel-value tabular" id="sidePhone" style="color:#10b981;">-</span>
          </div>
          <div class="intel-item">
            <span class="intel-label">Prioridade / Tier</span>
            <span class="intel-value tabular" id="sidePrioTier">-</span>
          </div>
          <div class="intel-item">
            <span class="intel-label">Vendedor Atribuído</span>
            <span class="intel-value" id="sideVendor">-</span>
          </div>
          <div class="intel-item" style="grid-column: span 2;">
            <span class="intel-label">Última Interação</span>
            <span class="intel-value tabular" id="sideLastInteraction" style="font-size:0.75rem;color:var(--color-text-secondary);">-</span>
          </div>
          <div class="intel-item" style="grid-column: span 2;">
            <span class="intel-label">Próxima Ação Definida</span>
            <span class="intel-value" id="sideNextAction" style="color:#f59e0b;">Realizar primeira ligação</span>
          </div>
        </div>

        <!-- QUICK ACTION BUTTONS -->
        <div class="action-btn-grid">
          <a id="btnCallLead" href="#" class="btn-action btn-call" style="font-size:0.88rem;padding:0.75rem;" onclick="handleStartCall()">
            📞 Ligar Direto (Celular)
          </a>
          <a id="btnWaCallLead" href="#" target="_blank" rel="noopener" class="btn-action btn-wa" style="font-size:0.88rem;padding:0.75rem;" onclick="recordQuickWaCall(selectedLead?.slug)">
            📱 Ligar no WhatsApp (Sem Ban)
          </a>
          <a id="btnOpenDemo" href="#" target="_blank" rel="noopener" class="btn-action btn-demo">
            🌐 Abrir Demo
          </a>
          <button type="button" id="btnWaLead" class="btn-action btn-wa" onclick="sendWhatsAppForCurrentLead()">
            ⚡ WhatsApp 1-Clique (Automático)
          </button>
          <button type="button" class="btn-action" style="background:#18181b;color:var(--color-gold);border-color:rgba(223,184,88,0.4);" onclick="copyLeadMessage()">
            📋 Copiar Mensagem
          </button>
          <button type="button" class="btn-action" style="background:#7c2d12;border-color:#ea580c;color:#fed7aa;font-weight:700;" onclick="openScheduleMeetingModal()">
            📅 Agendar Reunião
          </button>
          <button type="button" class="btn-action btn-hot" onclick="openLogModal('hot')">
            🔥 Marcar HOT
          </button>
          <button type="button" class="btn-action btn-deal" onclick="openLogModal('deal')">
            🤝 Venda Fechada
          </button>
          <button type="button" class="btn-action" style="background:#f59e0b;color:#09090b;font-weight:700;" onclick="openLogModal('no_answer')">
            🔄 Não Atendeu
          </button>
          <button type="button" class="btn-action" style="background:rgba(239,68,68,0.22);border-color:#ef4444;color:#fca5a5;font-weight:700;" onclick="quickMarkAlreadyHasSite()">
            🚫 Já Tem Site (Perdido)
          </button>
          <button type="button" class="btn-action" style="background:#1e1e24;border-color:rgba(225,48,108,0.5);color:#f43f5e;font-weight:700;" onclick="openEditInstagramModal()">
            ✏️ Corrigir Instagram
          </button>
          <button type="button" class="btn-action btn-delete" style="grid-column: span 2;" onclick="deleteCurrentLead()">
            🗑️ Excluir Contato Inválido
          </button>
        </div>

        <!-- DYNAMIC SCRIPTS SELECTOR & TEXT -->
        <div class="script-box">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <label class="intel-label">Script Comercial Dinâmico:</label>
            <button type="button" class="btn-top" style="padding:0.25rem 0.55rem;font-size:0.75rem;" onclick="copyActiveScript()">
              📋 Copiar Script
            </button>
          </div>
          <select id="scriptSelector" class="script-select" onchange="renderActiveScript()">
            <option value="script_1">SCRIPT 1 — PRIMEIRA LIGAÇÃO</option>
            <option value="script_2">SCRIPT 2 — FALAR COM O DECISOR</option>
            <option value="script_3">SCRIPT 3 — APRESENTAÇÃO DA DEMO</option>
            <option value="script_4">SCRIPT 4 — CLIENTE INTERESSADO</option>
            <option value="script_5">SCRIPT 5 — OBJEÇÃO: JÁ TENHO INSTAGRAM</option>
            <option value="script_objecao_site">SCRIPT 5.1 — OBJEÇÃO: JÁ TEMOS SITE (SHOWROOM MOBILE)</option>
            <option value="script_6">SCRIPT 6 — OBJEÇÃO: ESTÁ CARO</option>
            <option value="script_7">SCRIPT 7 — OBJEÇÃO: VOU PENSAR</option>
            <option value="script_8">SCRIPT 8 — NÃO ATENDEU (REAGENDAR RETORNO)</option>
            <option value="script_9">SCRIPT 9 — FOLLOW-UP</option>
            <option value="script_10">SCRIPT 10 — CONFIRMAÇÃO DE REUNIÃO (AGENDADA)</option>
            <option value="script_mensagem">💬 SCRIPT DE MENSAGEM (WHATSAPP &amp; INSTAGRAM DIRECT)</option>
          </select>
          <div id="scriptDisplay" class="script-text">Carregando script...</div>
        </div>

        <!-- LOG INTERACTION BUTTON -->
        <button type="button" class="btn-top btn-top-gold" style="width:100%;justify-content:center;padding:0.75rem;font-weight:700;" onclick="openLogModal('general')">
          📝 Registrar Resposta da Ligação (Obrigatório)
        </button>

        <!-- RECENT CALL HISTORY FOR SELECTED LEAD -->
        <div>
          <div class="intel-label" style="margin-bottom:6px;">Histórico de Respostas Deste Lead:</div>
          <div id="leadHistoryBox" style="font-size:0.75rem;color:var(--color-text-secondary);max-height:160px;overflow-y:auto;background:#09090b;padding:0.6rem;border:1px solid var(--border-subtle);display:flex;flex-direction:column;gap:6px;">
            Nenhuma resposta anotada ainda.
          </div>
        </div>
      </aside>
    </div>
  </div>

  <!-- MODAL: REGISTRO DE RESPOSTA DA LIGAÇÃO (OBRIGATÓRIO) -->
  <div id="logModal" class="modal-backdrop" onclick="if(event.target===this) closeLogModal()">
    <div class="modal-box">
      <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--border-subtle);padding-bottom:0.75rem;margin-bottom:1rem;">
        <h3 id="modalTitle" style="font-family:var(--font-display);font-size:1.35rem;text-transform:uppercase;color:var(--color-gold);">
          Registrar Resposta da Ligação
        </h3>
        <button type="button" class="btn-top" onclick="closeLogModal()">✕</button>
      </div>

      <form id="logForm" onsubmit="submitInteraction(event)">
        <div class="form-group">
          <label class="form-label">Desfecho da Chamada</label>
          <select id="modalCallOutcome" class="form-control" onchange="syncOutcomeToStage()">
            <option value="interested">🔥 Cliente Demonstrou Interesse (Avançar Funil)</option>
            <option value="answered">📞 Atendeu / Decisor Conversou</option>
            <option value="meeting_set">⏰ Demonstração / Reunião Agendada</option>
            <option value="proposal_sent">📄 Proposta Enviada</option>
            <option value="deal_closed">🤝 Venda Fechada / Pagamento Recebido</option>
            <option value="no_answer">🔄 Não Atendeu (Programar Retorno para Retomada)</option>
            <option value="busy">⏳ Ocupado / Pediu para Ligar Mais Tarde</option>
            <option value="objection">💬 Apresentou Objeção (Trabalhar)</option>
            <option value="not_decision_maker">👤 Secretária / Decisor Ausente</option>
            <option value="rejected">⛔ Recusou / Sem Perfil Comercial</option>
          </select>
        </div>

        <div class="form-group">
          <label class="form-label">Anotação da Resposta do Cliente <strong style="color:#ef4444;">* (Obrigatório)</strong></label>
          <textarea id="modalNotes" required class="form-control" rows="3" placeholder="REGRA COMERCIAL: Anote exatamente o que o cliente ou atendente respondeu (ex: 'Falou com o sócio Carlos, ele gostou da vitrine e pediu para retornar às 16h', ou 'Chamou até cair na caixa postal')."></textarea>
        </div>

        <div class="form-group">
          <label class="form-label">Próxima Ação Definida <span style="color:#f59e0b;">(Obrigatória para HOT e Retomadas)</span></label>
          <input type="text" id="modalNextAction" class="form-control" placeholder="Ex: Retornar amanhã às 10h para falar com o proprietário" />
        </div>

        <div class="form-group">
          <label class="form-label">Data &amp; Hora da Retomada / Próximo Contato</label>
          <input type="datetime-local" id="modalScheduledAt" class="form-control" />
        </div>

        <div class="form-group" style="display:grid;grid-template-columns:1fr 1fr;gap:0.75rem;">
          <div>
            <label class="form-label">Nova Etapa do Funil</label>
            <select id="modalStage" class="form-control">
              <option value="primeira_ligacao">2. Primeira Ligação</option>
              <option value="decisor">3. Decisor Identificado</option>
              <option value="apresentacao_demo">4. Apresentação da Demo</option>
              <option value="qualificacao">5. Cliente Interessado</option>
              <option value="proposta">6. Proposta Enviada</option>
              <option value="negociacao">7. Em Negociação</option>
              <option value="fechamento">8. Venda Fechada</option>
              <option value="perdido">9. Perdido / Recusado</option>
            </select>
          </div>
          <div>
            <label class="form-label">Classificação da Oportunidade</label>
            <select id="modalClassification" class="form-control">
              <option value="WARM">⚡ WARM (Potencial / Abertura)</option>
              <option value="HOT">🔥 HOT (Interessado / Negociação)</option>
              <option value="COLD">❄️ COLD (Ainda sem resposta)</option>
              <option value="LOST">⛔ LOST (Recusa definitiva)</option>
            </select>
          </div>
        </div>

        <div class="form-group" id="groupDealValue" style="display:none;">
          <label class="form-label">Valor do Contrato / Fechamento (R$)</label>
          <input type="number" step="0.01" id="modalDealValue" class="form-control" placeholder="Ex: 5000.00" />
        </div>

        <div style="display:flex;justify-content:flex-end;gap:0.75rem;margin-top:1.25rem;">
          <button type="button" class="btn-top" onclick="closeLogModal()">Cancelar</button>
          <button type="submit" class="btn-top btn-top-gold" style="font-weight:700;">Salvar e Atualizar Lead</button>
        </div>
      </form>
    </div>
  </div>

  <script>
    const SCRIPTS = {scripts_json};
    let currentVendorView = "bruce";
    let currentOutcomeFilter = "all";
    let allLeads = [];
    let selectedLead = null;
    let globalStats = {{}};

    async function loadData() {{
      try {{
        // Load stats from API or compute from local distribution
        let statsLoaded = false;
        try {{
          const statsRes = await fetch("/api/sales/stats");
          if (statsRes.ok) {{
            globalStats = await statsRes.json();
            renderStats();
            statsLoaded = true;
          }}
        }} catch (e) {{}}

        // Load leads from API, or fallback to static sales_distribution_400.json
        let leadsLoaded = false;
        try {{
          const leadsRes = await fetch("/api/sales/leads");
          if (leadsRes.ok) {{
            const data = await leadsRes.json();
            allLeads = data.items || data;
            leadsLoaded = true;
          }}
        }} catch (e) {{}}

        if (!leadsLoaded) {{
          // Production static fallback for Vercel
          const staticRes = await fetch("/demos/sales_distribution_400.json");
          if (staticRes.ok) {{
            allLeads = await staticRes.json();
            leadsLoaded = true;
          }} else {{
            const staticResAlt = await fetch("/sales_distribution_400.json");
            if (staticResAlt.ok) {{
              allLeads = await staticResAlt.json();
              leadsLoaded = true;
            }}
          }}
        }}

        // Filter out deleted contacts from localStorage
        filterDeletedLeads();

        // Sync local storage state for logged answers if running static
        syncLocalStoredInteractions();

        if (!statsLoaded && allLeads.length > 0) {{
          globalStats = {{
            bruce: computeVendorStats(allLeads.filter(x => x.assigned_vendor === "bruce")),
            gabriel: computeVendorStats(allLeads.filter(x => x.assigned_vendor === "gabriel")),
            general: computeVendorStats(allLeads)
          }};
          renderStats();
        }}

        updateOutcomePillsCount();
        applyFilters();
      }} catch (err) {{
        console.error("Erro carregando dados de vendas:", err);
      }}
    }}

    
    function getDeletedSlugs() {{
      try {{
        return JSON.parse(localStorage.getItem("brag_deleted_slugs_v1") || "[]");
      }} catch (e) {{
        return [];
      }}
    }}

    function filterDeletedLeads() {{
      const deletedSlugs = getDeletedSlugs();
      if (deletedSlugs.length > 0) {{
        const delSet = new Set(deletedSlugs);
        allLeads = allLeads.filter(x => !delSet.has(x.slug));
      }}
    }}

    async function deleteLeadBySlug(slug, name) {{
      if (!slug) return;
      const confirmMsg = `Deseja realmente EXCLUIR o contato "${{name || slug}}" do CRM?\n\nEsta ação removerá o contato inválido da lista de vendas e recalculará as metas e métricas.`;
      if (!confirm(confirmMsg)) return;

      // 1. Salvar no localStorage para persistência imediata mesmo no Vercel
      const deletedSlugs = getDeletedSlugs();
      if (!deletedSlugs.includes(slug)) {{
        deletedSlugs.push(slug);
        localStorage.setItem("brag_deleted_slugs_v1", JSON.stringify(deletedSlugs));
      }}

      // 2. Chamar API de exclusão no backend local se disponível
      try {{
        await fetch("/api/sales/delete-lead", {{
          method: "POST",
          headers: {{ "Content-Type": "application/json" }},
          body: JSON.stringify({{ slug: slug }})
        }});
      }} catch (e) {{}}

      // 3. Remover da lista em memória
      allLeads = allLeads.filter(x => x.slug !== slug);

      // 4. Se o lead excluído for o selecionado no momento, limpar
      if (selectedLead && selectedLead.slug === slug) {{
        selectedLead = null;
      }}

      // 5. Recalcular métricas e atualizar interface
      globalStats = {{
        bruce: computeVendorStats(allLeads.filter(x => x.assigned_vendor === "bruce")),
        gabriel: computeVendorStats(allLeads.filter(x => x.assigned_vendor === "gabriel")),
        general: computeVendorStats(allLeads)
      }};
      renderStats();
      updateOutcomePillsCount();
      applyFilters();

      alert(`Contato "${{name || slug}}" excluído com sucesso!`);
    }}

    function deleteCurrentLead() {{
      if (!selectedLead) {{
        alert("Selecione um contato para excluir.");
        return;
      }}
      deleteLeadBySlug(selectedLead.slug, selectedLead.company_name);
    }}

    
    let agendaVendorFilter = "all";

    function openAgendaModal() {{
      renderAgendaTable();
      document.getElementById("agendaModal").classList.add("open");
    }}

    function closeAgendaModal() {{
      document.getElementById("agendaModal").classList.remove("open");
    }}

    function setAgendaVendorFilter(v) {{
      agendaVendorFilter = v;
      ["all", "bruce", "gabriel"].forEach(name => {{
        const btn = document.getElementById("agendaFilter" + name.charAt(0).toUpperCase() + name.slice(1));
        if (btn) {{
          if (name === v) {{
            btn.style.background = "#ffffff";
            btn.style.color = "#09090b";
            btn.style.fontWeight = "700";
          }} else {{
            btn.style.background = "";
            btn.style.color = "";
            btn.style.fontWeight = "";
          }}
        }}
      }});
      renderAgendaTable();
    }}

    function openScheduleMeetingModal() {{
      if (!selectedLead) {{
        alert("Selecione um cliente primeiro.");
        return;
      }}
      document.getElementById("schMeetingCompany").value = selectedLead.company_name;
      document.getElementById("schMeetingContact").value = selectedLead.contact_name || "";
      document.getElementById("schMeetingLink").value = selectedLead.meeting_link || "";
      document.getElementById("schMeetingNotes").value = selectedLead.meeting_notes || selectedLead.notes || "";
      
      // Default to tomorrow 10:00 if not set
      if (selectedLead.meeting_scheduled_at) {{
        const dt = new Date(selectedLead.meeting_scheduled_at);
        const yyyy = dt.getFullYear();
        const mm = String(dt.getMonth() + 1).padStart(2, '0');
        const dd = String(dt.getDate()).padStart(2, '0');
        const hh = String(dt.getHours()).padStart(2, '0');
        const min = String(dt.getMinutes()).padStart(2, '0');
        document.getElementById("schMeetingDatetime").value = `${{yyyy}}-${{mm}}-${{dd}}T${{hh}}:${{min}}`;
      }} else {{
        const tomorrow = new Date();
        tomorrow.setDate(tomorrow.getDate() + 1);
        tomorrow.setHours(10, 0, 0, 0);
        const yyyy = tomorrow.getFullYear();
        const mm = String(tomorrow.getMonth() + 1).padStart(2, '0');
        const dd = String(tomorrow.getDate()).padStart(2, '0');
        document.getElementById("schMeetingDatetime").value = `${{yyyy}}-${{mm}}-${{dd}}T10:00`;
      }}

      document.getElementById("scheduleMeetingModal").classList.add("open");
    }}

    function closeScheduleMeetingModal() {{
      document.getElementById("scheduleMeetingModal").classList.remove("open");
    }}

    async function submitScheduledMeeting(e) {{
      e.preventDefault();
      if (!selectedLead) return;

      const dt = document.getElementById("schMeetingDatetime").value;
      const contact = document.getElementById("schMeetingContact").value.trim();
      const link = document.getElementById("schMeetingLink").value.trim();
      const notes = document.getElementById("schMeetingNotes").value.trim();

      if (!dt) {{
        alert("Por favor selecione a data e o horário da reunião.");
        return;
      }}

      // Atualiza o lead
      selectedLead.meeting_scheduled_at = dt;
      selectedLead.scheduled_callback_at = dt;
      selectedLead.meeting_link = link;
      selectedLead.meeting_notes = notes;
      selectedLead.last_call_outcome = "meeting_set";
      selectedLead.stage = "reuniao_agendada";
      selectedLead.classification = "HOT";
      if (contact) selectedLead.contact_name = contact;
      selectedLead.next_action = `Reunião agendada para ${{new Date(dt).toLocaleString('pt-BR')}}`;
      selectedLead.last_interaction_at = new Date().toISOString();

      // Salva no LocalStorage
      try {{
        const stored = JSON.parse(localStorage.getItem("brag_sales_interactions_v1") || "{{}}");
        stored[selectedLead.slug] = Object.assign(stored[selectedLead.slug] || {{}}, {{
          meeting_scheduled_at: dt,
          scheduled_callback_at: dt,
          meeting_link: link,
          meeting_notes: notes,
          contact_name: selectedLead.contact_name,
          last_call_outcome: "meeting_set",
          stage: "reuniao_agendada",
          classification: "HOT",
          next_action: selectedLead.next_action,
          last_interaction_at: selectedLead.last_interaction_at
        }});
        localStorage.setItem("brag_sales_interactions_v1", JSON.stringify(stored));
      }} catch (err) {{}}

      // Envia ao backend local se disponível
      try {{
        await fetch("/api/sales/interaction", {{
          method: "POST",
          headers: {{ "Content-Type": "application/json" }},
          body: JSON.stringify({{
            slug: selectedLead.slug,
            vendor: selectedLead.assigned_vendor,
            interaction_type: "call",
            script_used: "script_10",
            call_outcome: "meeting_set",
            notes: notes || "Reunião agendada com decisor",
            next_action: selectedLead.next_action,
            scheduled_at: dt,
            new_classification: "HOT",
            new_stage: "reuniao_agendada",
            meeting_scheduled_at: dt,
            meeting_notes: notes
          }})
        }});
      }} catch (err) {{}}

      closeScheduleMeetingModal();
      updateAgendaCounts();
      updateOutcomePillsCount();
      applyFilters();
      selectLead(selectedLead.slug);

      // Oferece copiar o script de confirmação
      if (confirm(`Reunião agendada com sucesso para ${{new Date(dt).toLocaleString('pt-BR')}}!\n\nDeseja copiar a mensagem de confirmação para mandar no WhatsApp de ${{selectedLead.company_name}} agora?`)) {{
        sendMeetingConfirmationWhatsApp(selectedLead.slug);
      }}
    }}

    function sendMeetingConfirmationWhatsApp(slug) {{
      const item = allLeads.find(x => x.slug === slug);
      if (!item) return;

      const vendorName = item.assigned_vendor === "bruce" ? "Bruce" : "Gabriel";
      const dtStr = item.meeting_scheduled_at ? new Date(item.meeting_scheduled_at).toLocaleString("pt-BR") : "Horário a combinar";
      const contactName = item.contact_name || "Diretoria";
      
      const msg = `Olá, ${{contactName}}! Tudo bem? Aqui é ${{vendorName}}, da BRAG International.\n\n` +
        `Confirmando nossa reunião agendada para conversarmos sobre a implementação oficial do Showroom Digital da *${{item.company_name}}*:\n\n` +
        `📌 Data e Horário: ${{dtStr}}\n` +
        (item.meeting_link ? `🌐 Link da Reunião: ${{item.meeting_link}}\n` : ``) +
        `📱 Demonstração do Projeto: ${{item.demo_url}}\n\n` +
        `Estarei pronto para te apresentar os detalhes técnicos e comerciais em 15 minutos objetivos. Qualquer ajuste de horário só me avisar por aqui!`;

      navigator.clipboard.writeText(msg);

      const phoneClean = (item.whatsapp_e164 || item.phone || "").replace(/\D/g, "");
      if (phoneClean) {{
        window.open(`https://wa.me/${{phoneClean}}?text=${{encodeURIComponent(msg)}}`, "_blank", "noopener,noreferrer");
      }} else {{
        alert("Mensagem de confirmação copiada para a área de transferência!");
      }}
    }}

    function getScheduledMeetingsList() {{
      return allLeads.filter(d => {{
        return !!d.meeting_scheduled_at || d.stage === "reuniao_agendada" || d.last_call_outcome === "meeting_set";
      }}).sort((a, b) => {{
        const tA = a.meeting_scheduled_at ? new Date(a.meeting_scheduled_at).getTime() : 0;
        const tB = b.meeting_scheduled_at ? new Date(b.meeting_scheduled_at).getTime() : 0;
        return tA - tB;
      }});
    }}

    function updateAgendaCounts() {{
      const allMeetings = getScheduledMeetingsList();
      const bruceMeetings = allMeetings.filter(x => x.assigned_vendor === "bruce");
      const gabrielMeetings = allMeetings.filter(x => x.assigned_vendor === "gabriel");

      const topCountEl = document.getElementById("topAgendaCount");
      if (topCountEl) topCountEl.textContent = allMeetings.length;

      const pillMeetingCount = document.getElementById("countPillMeeting");
      if (pillMeetingCount) {{
        const base = allLeads.filter(d => currentVendorView === "general" || d.assigned_vendor === currentVendorView);
        pillMeetingCount.textContent = base.filter(d => !!d.meeting_scheduled_at || d.stage === "reuniao_agendada" || d.last_call_outcome === "meeting_set").length;
      }}

      const kpiTot = document.getElementById("agendaKpiTotal");
      if (kpiTot) kpiTot.textContent = allMeetings.length;

      const kpiB = document.getElementById("agendaKpiBruce");
      if (kpiB) kpiB.textContent = bruceMeetings.length;

      const kpiG = document.getElementById("agendaKpiGabriel");
      if (kpiG) kpiG.textContent = gabrielMeetings.length;

      const kpiNext = document.getElementById("agendaKpiNext");
      if (kpiNext) {{
        const now = new Date().getTime();
        const upcoming = allMeetings.filter(x => x.meeting_scheduled_at && new Date(x.meeting_scheduled_at).getTime() >= (now - 3600000));
        if (upcoming.length > 0) {{
          const first = upcoming[0];
          const d = new Date(first.meeting_scheduled_at);
          kpiNext.textContent = `${{String(d.getDate()).padStart(2, '0')}}/${{String(d.getMonth()+1).padStart(2, '0')}} às ${{String(d.getHours()).padStart(2, '0')}}:${{String(d.getMinutes()).padStart(2, '0')}}`;
        }} else if (allMeetings.length > 0) {{
          kpiNext.textContent = `${{allMeetings.length}} agendada(s)`;
        }} else {{
          kpiNext.textContent = "Nenhuma";
        }}
      }}
    }}

    function renderAgendaTable() {{
      const q = (document.getElementById("agendaSearch")?.value || "").toLowerCase().trim();
      let list = getScheduledMeetingsList();

      if (agendaVendorFilter !== "all") {{
        list = list.filter(x => x.assigned_vendor === agendaVendorFilter);
      }}

      if (q) {{
        list = list.filter(x => {{
          const hay = `${{x.company_name}} ${{x.contact_name}} ${{x.phone}} ${{x.city}} ${{x.state}} ${{x.meeting_notes}}`.toLowerCase();
          return hay.includes(q);
        }});
      }}

      const tbody = document.getElementById("agendaTableBody");
      const empty = document.getElementById("agendaEmptyNotice");
      if (!tbody) return;

      if (list.length === 0) {{
        tbody.innerHTML = "";
        if (empty) empty.style.display = "block";
        return;
      }}
      if (empty) empty.style.display = "none";

      tbody.innerHTML = list.map(d => {{
        const dtFormatted = d.meeting_scheduled_at
          ? new Date(d.meeting_scheduled_at).toLocaleString("pt-BR", {{ day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" }})
          : "Horário a definir";

        const vendorBadge = d.assigned_vendor === "bruce"
          ? `<span style="color:#fbbf24;font-weight:700;font-family:var(--font-mono);font-size:0.75rem;">BRUCE</span>`
          : `<span style="color:#93c5fd;font-weight:700;font-family:var(--font-mono);font-size:0.75rem;">GABRIEL</span>`;

        return `
          <tr style="border-bottom:1px solid rgba(255,255,255,0.06);">
            <td style="padding:0.65rem 0.5rem;font-family:var(--font-mono);color:#fbbf24;font-weight:700;">
              ⏰ ${{dtFormatted}}
            </td>
            <td style="padding:0.65rem 0.5rem;">
              ${{vendorBadge}}
            </td>
            <td style="padding:0.65rem 0.5rem;">
              <strong style="color:#ffffff;font-size:0.95rem;">${{escapeHtml(d.company_name)}}</strong>
              <div style="font-size:0.75rem;color:var(--color-text-secondary);">${{escapeHtml(d.contact_name || "Diretoria")}} · ${{escapeHtml(d.city)}}/${{escapeHtml(d.state)}}</div>
            </td>
            <td style="padding:0.65rem 0.5rem;font-family:var(--font-mono);color:#34d399;">
              ${{escapeHtml(d.phone || d.whatsapp_e164)}}
            </td>
            <td style="padding:0.65rem 0.5rem;font-size:0.78rem;color:#d1d5db;max-width:18rem;">
              ${{escapeHtml(d.meeting_notes || d.notes || "Apresentação do showroom interativo")}}
            </td>
            <td style="padding:0.65rem 0.5rem;text-align:right;">
              <div style="display:inline-flex;gap:4px;">
                <button type="button" class="btn-top" style="padding:0.25rem 0.5rem;font-size:0.72rem;background:#25d366;color:#09090b;font-weight:700;border-color:#25d366;" title="Enviar Confirmação WhatsApp" onclick="sendMeetingConfirmationWhatsApp('${{d.slug}}')">
                  💬 Confirmar WA
                </button>
                <a href="${{d.demo_url}}" target="_blank" rel="noopener" class="btn-top" style="padding:0.25rem 0.5rem;font-size:0.72rem;">
                  🌐 Demo
                </a>
                <button type="button" class="btn-top" style="padding:0.25rem 0.5rem;font-size:0.72rem;" onclick="closeAgendaModal(); selectLead('${{d.slug}}');">
                  Ver Lead
                </button>
              </div>
            </td>
          </tr>
        `;
      }}).join("");
    }}

    function exportAgendaToCsv() {{
      const list = getScheduledMeetingsList();
      if (list.length === 0) {{
        alert("Nenhuma reunião agendada para exportar.");
        return;
      }}

      const csvRows = ["Data_Hora;Vendedor;Empresa;Contato;Telefone;Cidade;Estado;Demo_URL;Link_Reuniao;Pauta_Notas"];
      list.forEach(d => {{
        const dt = d.meeting_scheduled_at ? new Date(d.meeting_scheduled_at).toLocaleString("pt-BR") : "";
        const row = [
          `"${{dt}}"`,
          `"${{d.assigned_vendor}}"`,
          `"${{d.company_name.replace(/"/g, '""')}}"`,
          `"${{(d.contact_name || "").replace(/"/g, '""')}}"`,
          `"${{d.phone || d.whatsapp_e164 || ""}}"`,
          `"${{d.city || ""}}"`,
          `"${{d.state || ""}}"`,
          `"${{d.demo_url || ""}}"`,
          `"${{d.meeting_link || ""}}"`,
          `"${{(d.meeting_notes || d.notes || "").replace(/"/g, '""')}}"`
        ];
        csvRows.push(row.join(";"));
      }});

      const blob = new Blob([csvRows.join(String.fromCharCode(10)) + String.fromCharCode(10)], {{ type: "text/csv;charset=utf-8;" }});
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `brag_agenda_reunioes_${{new Date().toISOString().slice(0, 10)}}.csv`;
      a.click();
      URL.revokeObjectURL(url);
    }}

    
    function buildWhatsAppChatOrCallUrl(item) {{
      const phoneDigits = (item.whatsapp_e164 || item.phone || "").replace(/\D/g, "");
      if (!phoneDigits) return "#";
      // Link direto para abrir a tela de conversa/chamada no WhatsApp sem pré-enviar texto (para ligar direto antes de mandar msg)
      return `https://wa.me/${{phoneDigits}}`;
    }}

    function recordQuickCall(slug) {{
      const item = allLeads.find(x => x.slug === slug);
      if (!item) return;
      item.calls_made = (item.calls_made || 0) + 1;
      item.last_interaction_at = new Date().toISOString();
      item.last_call_outcome = item.last_call_outcome || "calling";
      syncSingleLeadUpdate(item);
    }}

    function recordQuickWaCall(slug) {{
      const item = allLeads.find(x => x.slug === slug);
      if (!item) return;
      item.calls_made = (item.calls_made || 0) + 1;
      item.last_interaction_at = new Date().toISOString();
      item.last_call_outcome = "wa_call_started";
      syncSingleLeadUpdate(item);
    }}

    function syncSingleLeadUpdate(item) {{
      try {{
        const stored = JSON.parse(localStorage.getItem("brag_sales_interactions_v1") || "{{}}");
        stored[item.slug] = Object.assign(stored[item.slug] || {{}}, {{
          calls_made: item.calls_made,
          last_interaction_at: item.last_interaction_at,
          last_call_outcome: item.last_call_outcome
        }});
        localStorage.setItem("brag_sales_interactions_v1", JSON.stringify(stored));
      }} catch (e) {{}}
      updateOutcomePillsCount();
    }}

    
    function openEditInstagramModal() {{
      if (!selectedLead) {{
        alert("Selecione um cliente primeiro.");
        return;
      }}
      document.getElementById("editLeadName").value = selectedLead.company_name;
      document.getElementById("editLeadInstagram").value = selectedLead.instagram_username || "";
      document.getElementById("editLeadPhone").value = selectedLead.phone || "";
      document.getElementById("editInstagramModal").classList.add("open");
    }}

    function closeEditInstagramModal() {{
      document.getElementById("editInstagramModal").classList.remove("open");
    }}

    function saveInstagramCorrection(e) {{
      e.preventDefault();
      if (!selectedLead) return;

      const newIg = document.getElementById("editLeadInstagram").value.trim().replace(/^@/, "");
      const newPhone = document.getElementById("editLeadPhone").value.trim();

      if (!newIg) {{
        alert("Informe o usuário do Instagram.");
        return;
      }}

      selectedLead.instagram_username = newIg;
      selectedLead.instagram_url = `https://www.instagram.com/${{newIg}}/`;
      if (newPhone) selectedLead.phone = newPhone;

      // Persist in localStorage
      try {{
        const stored = JSON.parse(localStorage.getItem("brag_sales_interactions_v1") || "{{}}");
        stored[selectedLead.slug] = Object.assign(stored[selectedLead.slug] || {{}}, {{
          instagram_username: newIg,
          instagram_url: selectedLead.instagram_url,
          phone: selectedLead.phone
        }});
        localStorage.setItem("brag_sales_interactions_v1", JSON.stringify(stored));
      }} catch (err) {{}}

      closeEditInstagramModal();
      selectLead(selectedLead.slug);
      applyFilters();
      alert(`Instagram corrigido com sucesso para @${{newIg}}!`);
    }}

    async function quickMarkAlreadyHasSite() {{
      if (!selectedLead) {{
        alert("Selecione um lead primeiro.");
        return;
      }}

      const reason = prompt(
        `Marcar "${{selectedLead.company_name}}" como PERDIDO / DESQUALIFICADO?\n\n` +
        `Motivo: Já possui site estruturado ou não tem fit com o showroom digital.\n\n` +
        `Digite observações adicionais ou confirme:`,
        "Cliente já possui site próprio estruturado e operante"
      );

      if (reason === null) return;

      selectedLead.classification = "LOST";
      selectedLead.stage = "perdido";
      selectedLead.last_call_outcome = "already_has_website";
      selectedLead.notes = reason || "Já possui site próprio";
      selectedLead.next_action = "Desqualificado da prospecção ativa";
      selectedLead.last_interaction_at = new Date().toISOString();

      // Salva no LocalStorage
      try {{
        const stored = JSON.parse(localStorage.getItem("brag_sales_interactions_v1") || "{{}}");
        stored[selectedLead.slug] = Object.assign(stored[selectedLead.slug] || {{}}, {{
          classification: "LOST",
          stage: "perdido",
          last_call_outcome: "already_has_website",
          notes: selectedLead.notes,
          next_action: selectedLead.next_action,
          last_interaction_at: selectedLead.last_interaction_at
        }});
        localStorage.setItem("brag_sales_interactions_v1", JSON.stringify(stored));
      }} catch (err) {{}}

      // Envia ao backend local
      try {{
        await fetch("/api/sales/interaction", {{
          method: "POST",
          headers: {{ "Content-Type": "application/json" }},
          body: JSON.stringify({{
            slug: selectedLead.slug,
            vendor: selectedLead.assigned_vendor,
            interaction_type: "call",
            script_used: "script_objecao_site",
            call_outcome: "rejected",
            notes: selectedLead.notes,
            next_action: selectedLead.next_action,
            new_classification: "LOST",
            new_stage: "perdido"
          }})
        }});
      }} catch (err) {{}}

      updateOutcomePillsCount();
      applyFilters();
      selectLead(selectedLead.slug);
      alert(`Lead marcado como PERDIDO / DESQUALIFICADO (Já tem site). Ele foi movido para o filtro de Perdidos.`);
    }}

    function syncLocalStoredInteractions() {{
      try {{
        const stored = JSON.parse(localStorage.getItem("brag_sales_interactions_v1") || "{{}}");
        for (const slug in stored) {{
          const item = allLeads.find(x => x.slug === slug);
          if (item) {{
            const st = stored[slug];
            item.calls_made = st.calls_made || item.calls_made;
            item.calls_answered = st.calls_answered || item.calls_answered;
            item.last_call_outcome = st.last_call_outcome || item.last_call_outcome;
            item.last_interaction_at = st.last_interaction_at || item.last_interaction_at;
            item.classification = st.classification || item.classification;
            item.stage = st.stage || item.stage;
            item.notes = st.notes || item.notes;
            item.next_action = st.next_action || item.next_action;
            item.scheduled_callback_at = st.scheduled_callback_at || item.scheduled_callback_at;
          }}
        }}
      }} catch (e) {{}}
    }}

    function computeVendorStats(list) {{
      const st = {{
        total_leads: list.length,
        calls_made: list.reduce((acc, x) => acc + (x.calls_made || 0), 0),
        calls_answered: list.reduce((acc, x) => acc + (x.calls_answered || 0), 0),
        no_answer: list.filter(x => x.last_call_outcome === "no_answer" || (x.calls_made > 0 && x.calls_answered === 0)).length,
        decision_maker_contacted: list.reduce((acc, x) => acc + (x.decision_maker_contacted || 0), 0),
        demo_presented: list.reduce((acc, x) => acc + (x.demo_presented || 0), 0),
        interested: list.reduce((acc, x) => acc + (x.interested || 0), 0),
        proposal_sent: list.reduce((acc, x) => acc + (x.proposal_sent || 0), 0),
        negotiation_opened: list.reduce((acc, x) => acc + (x.negotiation_opened || 0), 0),
        deal_closed: list.reduce((acc, x) => acc + (x.deal_closed || 0), 0),
        revenue: list.reduce((acc, x) => acc + (x.deal_value || 0), 0),
        conversion_rate: 0,
        scheduled_callbacks: list.filter(x => !!x.scheduled_callback_at).length
      }};
      if (st.calls_made > 0) {{
        st.conversion_rate = parseFloat(((st.deal_closed / st.calls_made) * 100).toFixed(1));
      }}
      return st;
    }}

    function setVendorView(view) {{
      currentVendorView = view;
      document.getElementById("tabBtnBruce").className = "partner-tab" + (view === "bruce" ? " active-bruce" : "");
      document.getElementById("tabBtnGabriel").className = "partner-tab" + (view === "gabriel" ? " active-gabriel" : "");
      document.getElementById("tabBtnGeneral").className = "partner-tab" + (view === "general" ? " active-general" : "");
      const igTabBtn = document.getElementById("tabBtnInstagram");
      if (igTabBtn) igTabBtn.className = "partner-tab" + (view === "instagram" ? " active-bruce" : "");
      renderStats();
      updateOutcomePillsCount();
      applyFilters();
    }}

    function setOutcomeFilter(outcome) {{
      currentOutcomeFilter = outcome;
      document.querySelectorAll(".outcome-pill-btn").forEach(btn => btn.classList.remove("active"));
      const btnMap = {{
        "all": "pillAll",
        "pending": "pillPending",
        "answered": "pillAnswered",
        "interested": "pillInterested",
        "meeting": "pillMeeting",
        "lost": "pillLost",
        "no_answer": "pillNoAnswer",
        "deal": "pillDeal"
      }};
      const id = btnMap[outcome] || "pillAll";
      document.getElementById(id).classList.add("active");
      applyFilters();
    }}

    function updateOutcomePillsCount() {{
      const base = allLeads.filter(d => currentVendorView === "general" || d.assigned_vendor === currentVendorView);
      document.getElementById("countPillAll").textContent = base.length;
      document.getElementById("countPillPending").textContent = base.filter(d => !d.calls_made || d.calls_made === 0).length;
      document.getElementById("countPillAnswered").textContent = base.filter(d => (d.calls_answered || 0) > 0).length;
      document.getElementById("countPillInterested").textContent = base.filter(d => d.classification === "HOT" || d.stage === "qualificacao" || (d.interested || 0) > 0).length;
      document.getElementById("countPillNoAnswer").textContent = base.filter(d => d.last_call_outcome === "no_answer" || (d.calls_made > 0 && d.calls_answered === 0)).length;
      document.getElementById("countPillDeal").textContent = base.filter(d => (d.deal_closed || 0) > 0 || d.stage === "fechamento").length;
    }}

    function renderStats() {{
      const st = globalStats[currentVendorView] || {{
        total_leads: 0, calls_made: 0, calls_answered: 0, no_answer: 0, decision_maker_contacted: 0,
        demo_presented: 0, interested: 0, proposal_sent: 0, negotiation_opened: 0,
        deal_closed: 0, revenue: 0, conversion_rate: 0, scheduled_callbacks: 0
      }};

      document.getElementById("kpiTotalLeads").textContent = st.total_leads;
      document.getElementById("kpiCallsMade").textContent = st.calls_made;
      document.getElementById("kpiCallsAnswered").textContent = st.calls_answered;
      document.getElementById("kpiNoAnswer").textContent = st.no_answer;
      document.getElementById("kpiDecisors").textContent = st.decision_maker_contacted;
      document.getElementById("kpiInterested").textContent = st.interested;
      document.getElementById("kpiProposals").textContent = st.proposal_sent;
      document.getElementById("kpiDealsClosed").textContent = st.deal_closed;
      document.getElementById("kpiRevenue").textContent = "R$ " + Number(st.revenue || 0).toLocaleString("pt-BR", {{minimumFractionDigits: 2}});
      document.getElementById("kpiConversion").textContent = st.conversion_rate + "%";
      document.getElementById("kpiCallbacks").textContent = st.scheduled_callbacks;

      // Cálculo de Potencial a R$ 1.500 por lead
      const ticket = 1500;
      const potential = st.total_leads * ticket;
      document.getElementById("kpiRevenuePotential").textContent = "R$ " + potential.toLocaleString("pt-BR", {{minimumFractionDigits: 0}});
      document.getElementById("kpiSubPotential").textContent = `${{st.total_leads}} leads x R$ 1.500`;

      // Atualizar Simulação de Faturamento por Taxa de Conversão
      document.getElementById("simBaseCount").textContent = st.total_leads;
      document.getElementById("simMaxRevenue").textContent = "R$ " + potential.toLocaleString("pt-BR", {{minimumFractionDigits: 2}});

      const c5 = Math.round(st.total_leads * 0.05);
      const c10 = Math.round(st.total_leads * 0.10);
      const c15 = Math.round(st.total_leads * 0.15);
      const c20 = Math.round(st.total_leads * 0.20);
      const c30 = Math.round(st.total_leads * 0.30);

      document.getElementById("simP5").textContent = "R$ " + (c5 * ticket).toLocaleString("pt-BR", {{minimumFractionDigits: 0}});
      document.getElementById("simClients5").textContent = `~${{c5}} clientes`;

      document.getElementById("simP10").textContent = "R$ " + (c10 * ticket).toLocaleString("pt-BR", {{minimumFractionDigits: 0}});
      document.getElementById("simClients10").textContent = `~${{c10}} clientes`;

      document.getElementById("simP15").textContent = "R$ " + (c15 * ticket).toLocaleString("pt-BR", {{minimumFractionDigits: 0}});
      document.getElementById("simClients15").textContent = `~${{c15}} clientes`;

      document.getElementById("simP20").textContent = "R$ " + (c20 * ticket).toLocaleString("pt-BR", {{minimumFractionDigits: 0}});
      document.getElementById("simClients20").textContent = `~${{c20}} clientes`;

      document.getElementById("simP30").textContent = "R$ " + (c30 * ticket).toLocaleString("pt-BR", {{minimumFractionDigits: 0}});
      document.getElementById("simClients30").textContent = `~${{c30}} clientes`;

      document.getElementById("kpiSubOwner").textContent = currentVendorView === "bruce" ? "Carteira Bruce (229)" : (currentVendorView === "gabriel" ? "Carteira Gabriel (229)" : "Carteira Geral (458)");

      if (globalStats.bruce) {{
        document.getElementById("bruceMetaCalls").textContent = `${{globalStats.bruce.calls_made}} ligações · ${{globalStats.bruce.deal_closed}} vendas`;
      }}
      if (globalStats.gabriel) {{
        document.getElementById("gabrielMetaCalls").textContent = `${{globalStats.gabriel.calls_made}} ligações · ${{globalStats.gabriel.deal_closed}} vendas`;
      }}
    }}

    
    let currentMainView = "table"; // "table" or "kanban"
    let currentSegmentFilter = "all";

    function switchMainView(view) {{
      currentMainView = view;
      const btnTable = document.getElementById("btnViewTable");
      const btnKanban = document.getElementById("btnViewKanban");
      const tableCont = document.querySelector(".leads-table-container");
      const kanbanCont = document.getElementById("kanbanBoardContainer");

      if (view === "table") {{
        btnTable.classList.add("active");
        btnKanban.classList.remove("active");
        if (tableCont) tableCont.style.display = "";
        if (kanbanCont) kanbanCont.style.display = "none";
      }} else {{
        btnTable.classList.remove("active");
        btnKanban.classList.add("active");
        if (tableCont) tableCont.style.display = "none";
        if (kanbanCont) kanbanCont.style.display = "block";
      }}
      applyFilters();
    }}

    function setSegmentFilter(seg) {{
      currentSegmentFilter = seg;
      ["All", "Nautica", "Multimarcas", "Supercars", "Blindados"].forEach(name => {{
        const btn = document.getElementById("seg" + name);
        if (btn) {{
          if (name.toLowerCase() === seg.toLowerCase()) {{
            btn.classList.add("active");
          }} else {{
            btn.classList.remove("active");
          }}
        }}
      }});
      applyFilters();
    }}

    function updateSegmentCounts() {{
      const igOnlyTotal = allLeads.filter(d => !d.whatsapp_e164 || d.phone === "Via Instagram Direct" || d.outreach_channel === "Instagram Direct").length;
      const igCountEl = document.getElementById("igTabCount");
      if (igCountEl) igCountEl.textContent = igOnlyTotal;

      const activeList = currentVendorView === "general" || currentVendorView === "instagram" 
        ? allLeads 
        : allLeads.filter(x => x.assigned_vendor === currentVendorView);

      let cNautica = 0, cMulti = 0, cSuper = 0, cBlind = 0;
      activeList.forEach(d => {{
        const seg = (d.segment || "").toLowerCase();
        if (seg.includes("náutica") || seg.includes("nautica") || seg.includes("marina") || seg.includes("lancha")) cNautica++;
        else if (seg.includes("superesportivo") || seg.includes("luxo")) cSuper++;
        else if (seg.includes("blindad")) cBlind++;
        else cMulti++;
      }});

      const elN = document.getElementById("countSegNautica");
      const elM = document.getElementById("countSegMultimarcas");
      const elS = document.getElementById("countSegSupercars");
      const elB = document.getElementById("countSegBlindados");
      if (elN) elN.textContent = cNautica;
      if (elM) elM.textContent = cMulti;
      if (elS) elS.textContent = cSuper;
      if (elB) elB.textContent = cBlind;
    }}

    function renderKanbanBoard(leads) {{
      const colNew = document.getElementById("kColNew");
      const colApp = document.getElementById("kColApproached");
      const colInt = document.getElementById("kColInterested");
      const colMtg = document.getElementById("kColMeeting");
      const colWon = document.getElementById("kColWon");
      const colLost = document.getElementById("kColLost");

      if (!colNew) return;

      const buckets = {{
        new: [],
        approached: [],
        interested: [],
        meeting: [],
        won: [],
        lost: []
      }};

      leads.forEach(d => {{
        if ((d.deal_closed || 0) > 0 || (d.deal_value || 0) > 0 || d.stage === "fechamento") {{
          buckets.won.push(d);
        }} else if (d.classification === "LOST" || d.stage === "perdido" || d.last_call_outcome === "already_has_website") {{
          buckets.lost.push(d);
        }} else if (!!d.meeting_scheduled_at || d.stage === "reuniao_agendada" || d.last_call_outcome === "meeting_set") {{
          buckets.meeting.push(d);
        }} else if (d.classification === "HOT" || (d.interested || 0) > 0 || d.stage === "qualificacao" || d.stage === "proposta" || d.stage === "negociacao") {{
          buckets.interested.push(d);
        }} else if ((d.calls_made || 0) > 0) {{
          buckets.approached.push(d);
        }} else {{
          buckets.new.push(d);
        }}
      }});

      // Update counters
      document.getElementById("kCountNew").textContent = buckets.new.length;
      document.getElementById("kCountApproached").textContent = buckets.approached.length;
      document.getElementById("kCountInterested").textContent = buckets.interested.length;
      document.getElementById("kCountMeeting").textContent = buckets.meeting.length;
      document.getElementById("kCountWon").textContent = buckets.won.length;
      document.getElementById("kCountLost").textContent = buckets.lost.length;

      const renderCards = (list) => {{
        if (list.length === 0) {{
          return '<div style="text-align:center;padding:1.5rem;font-size:0.75rem;color:var(--color-text-secondary);">Nenhum lead nesta etapa.</div>';
        }}
        return list.map(d => {{
          const isSel = selectedLead && selectedLead.slug === d.slug;
          const vendorColor = d.assigned_vendor === "bruce" ? "#fbbf24" : "#93c5fd";
          const phoneDigits = (d.phone || "").replace(/\D/g, "");
          const waDigits = (d.whatsapp_e164 || d.phone || "").replace(/\D/g, "");

          return `
            <div class="kanban-card ${{isSel ? 'selected' : ''}}" onclick="selectLead('${{d.slug}}')">
              <div class="kanban-card-top">
                <span style="font-family:var(--font-mono);font-size:0.72rem;color:${{vendorColor}};font-weight:700;">
                  ${{d.assigned_vendor.toUpperCase()}} #${{String(d.vendor_rank).padStart(3, '0')}}
                </span>
                <span class="badge-prio badge-prio-${{d.priority.toLowerCase()}}">${{d.priority}}</span>
              </div>
              <div class="kanban-card-title">${{escapeHtml(d.company_name)}}</div>
              <div class="kanban-card-sub">${{escapeHtml(d.city || '')}}/${{escapeHtml(d.state || '')}} · ${{escapeHtml(d.segment || '')}}</div>
              <div class="kanban-card-phone">📞 ${{escapeHtml(d.phone || 'Sem telefone')}}</div>
              
              <div style="display:flex;gap:4px;margin-bottom:8px;">
                <a href="${{phoneDigits ? ('tel:+' + phoneDigits) : '#'}}" class="btn-call-direct" style="padding:0.25rem 0.5rem;font-size:0.72rem;" onclick="event.stopPropagation(); recordQuickCall('${{d.slug}}');">
                  📞 Ligar
                </a>
                <a href="https://wa.me/${{waDigits}}" target="_blank" rel="noopener" class="btn-wa-call" style="padding:0.25rem 0.5rem;font-size:0.72rem;" onclick="event.stopPropagation(); recordQuickWaCall('${{d.slug}}');">
                  📱 WA
                </a>
                <button type="button" class="btn-top" style="padding:0.25rem 0.5rem;font-size:0.72rem;" onclick="event.stopPropagation(); sendWhatsAppForSlug('${{d.slug}}');">
                  ⚡ 1-Clique
                </button>
              </div>

              <div class="kanban-card-footer">
                <span style="font-family:var(--font-mono);color:var(--color-text-secondary);">Score: ${{d.score}}</span>
                ${{d.instagram_username ? `<a href="${{d.instagram_url || ('https://www.instagram.com/' + d.instagram_username + '/')}}" target="_blank" rel="noopener" style="color:#e1306c;font-weight:700;text-decoration:none;" onclick="event.stopPropagation()">@${{escapeHtml(d.instagram_username)}}</a>` : ''}}
              </div>
            </div>
          `;
        }}).join("");
      }};

      colNew.innerHTML = renderCards(buckets.new);
      colApp.innerHTML = renderCards(buckets.approached);
      colInt.innerHTML = renderCards(buckets.interested);
      colMtg.innerHTML = renderCards(buckets.meeting);
      colWon.innerHTML = renderCards(buckets.won);
      colLost.innerHTML = renderCards(buckets.lost);
    }}

    function applyFilters() {{
      const q = (document.getElementById("salesSearch") ? document.getElementById("salesSearch").value : "").toLowerCase().trim();
      const prio = document.getElementById("filterPriority") ? document.getElementById("filterPriority").value : "all";
      const classif = document.getElementById("filterClassification") ? document.getElementById("filterClassification").value : "all";
      const stage = document.getElementById("filterStage") ? document.getElementById("filterStage").value : "all";
      const sortOpt = document.getElementById("filterSort") ? document.getElementById("filterSort").value : "rank_asc";

      updateSegmentCounts();

      let filtered = allLeads.filter(d => {{
        const isIgOnly = !d.whatsapp_e164 || d.phone === "Via Instagram Direct" || d.outreach_channel === "Instagram Direct";
        if (currentVendorView === "instagram") {{
          if (!isIgOnly) return false;
        }} else if (currentVendorView !== "general" && d.assigned_vendor !== currentVendorView) {{
          return false;
        }}
        if (prio !== "all" && d.priority !== prio) return false;
        if (classif !== "all" && d.classification !== classif) return false;
        if (stage !== "all" && d.stage !== stage) return false;

        // Segment Filter
        if (currentSegmentFilter !== "all") {{
          const s = (d.segment || "").toLowerCase();
          if (currentSegmentFilter === "nautica" && !(s.includes("náutica") || s.includes("nautica") || s.includes("marina") || s.includes("lancha"))) return false;
          if (currentSegmentFilter === "supercars" && !(s.includes("superesportivo") || s.includes("luxo"))) return false;
          if (currentSegmentFilter === "blindados" && !s.includes("blindad")) return false;
          if (currentSegmentFilter === "multimarcas" && (s.includes("náutica") || s.includes("nautica") || s.includes("superesportivo") || s.includes("blindad"))) return false;
        }}

        // Outcome Pills Filter
        if (currentOutcomeFilter === "pending" && (d.calls_made || 0) > 0) return false;
        if (currentOutcomeFilter === "answered" && (d.calls_answered || 0) === 0) return false;
        if (currentOutcomeFilter === "interested" && !(d.classification === "HOT" || d.stage === "qualificacao" || (d.interested || 0) > 0)) return false;
        if (currentOutcomeFilter === "meeting" && !(!!d.meeting_scheduled_at || d.stage === "reuniao_agendada" || d.last_call_outcome === "meeting_set")) return false;
        if (currentOutcomeFilter === "lost" && !(d.classification === "LOST" || d.stage === "perdido" || d.last_call_outcome === "already_has_website")) return false;
        if (currentOutcomeFilter === "no_answer" && !(d.last_call_outcome === "no_answer" || (d.calls_made > 0 && d.calls_answered === 0))) return false;
        if (currentOutcomeFilter === "deal" && !((d.deal_closed || 0) > 0 || d.stage === "fechamento")) return false;

        if (!q) return true;
        const hay = `${{d.company_name}} ${{d.phone}} ${{d.instagram_username}} ${{d.city}} ${{d.state}} ${{d.contact_name}} ${{d.slug}} ${{d.notes || ''}}`.toLowerCase();
        return hay.includes(q);
      }});

      // Apply Sorting
      if (sortOpt === "score_desc") {{
        filtered.sort((a, b) => (b.score || 0) - (a.score || 0));
      }} else if (sortOpt === "recent_interaction") {{
        filtered.sort((a, b) => {{
          const ta = a.last_interaction_at || "1970-01-01";
          const tb = b.last_interaction_at || "1970-01-01";
          return tb.localeCompare(ta);
        }});
      }} else if (sortOpt === "name_asc") {{
        filtered.sort((a, b) => (a.company_name || "").localeCompare(b.company_name || ""));
      }} else {{
        filtered.sort((a, b) => (a.vendor_rank || 0) - (b.vendor_rank || 0));
      }}

      document.getElementById("filterCount").textContent = filtered.length;
      renderTable(filtered);
      renderMobileCards(filtered);
      renderKanbanBoard(filtered);

      if (filtered.length > 0) {{
        if (!selectedLead || !filtered.find(x => x.slug === selectedLead.slug)) {{
          selectLead(filtered[0].slug);
        }}
      }}
    }}

    
    let currentMobileView = "leads";

    function switchMobileView(view) {{
      currentMobileView = view;
      const tabLeads = document.getElementById("tabMobileLeads");
      const tabAsst = document.getElementById("tabMobileAssistant");
      const cardsCont = document.getElementById("mobileCardsContainer");
      const asstSidebar = document.querySelector(".assistant-sidebar");

      if (view === "leads") {{
        if (tabLeads) tabLeads.classList.add("active");
        if (tabAsst) tabAsst.classList.remove("active");
        if (cardsCont) cardsCont.style.display = "flex";
        if (asstSidebar) asstSidebar.classList.remove("mobile-active");
      }} else {{
        if (tabLeads) tabLeads.classList.remove("active");
        if (tabAsst) tabAsst.classList.add("active");
        if (cardsCont) cardsCont.style.display = "none";
        if (asstSidebar) asstSidebar.classList.add("mobile-active");
        if (asstSidebar) asstSidebar.scrollIntoView({{ behavior: "smooth" }});
      }}
    }}

    function renderMobileCards(leads) {{
      const cont = document.getElementById("mobileCardsContainer");
      const mCount = document.getElementById("mTabLeadsCount");
      if (mCount) mCount.textContent = leads.length;
      if (!cont) return;

      if (leads.length === 0) {{
        cont.innerHTML = `<div style="text-align:center;padding:2rem;color:var(--color-text-secondary);background:var(--color-bg-elevated);border:1px solid var(--border-subtle);">Nenhum lead encontrado com os filtros atuais.</div>`;
        return;
      }}

      cont.innerHTML = leads.map(d => {{
        const isSel = selectedLead && selectedLead.slug === d.slug;
        const phoneDigits = (d.phone || "").replace(/\D/g, "");
        const waDigits = (d.whatsapp_e164 || d.phone || "").replace(/\D/g, "");

        let badgeStatus = `<span style="color:#9ca3af;font-size:0.75rem;font-family:var(--font-mono);">⏳ Pendente</span>`;
        if ((d.deal_closed || 0) > 0 || (d.deal_value || 0) > 0 || d.stage === "fechamento") {{
          badgeStatus = `<span style="color:#10b981;font-weight:800;font-size:0.75rem;font-family:var(--font-mono);background:rgba(16,185,129,0.15);padding:2px 6px;border:1px solid rgba(16,185,129,0.4);">🤝 Venda (R$ ${{Number(d.deal_value || 1550).toLocaleString('pt-BR')}})</span>`;
        }} else if (d.last_call_outcome === "no_answer" || (d.calls_made > 0 && d.calls_answered === 0)) {{
          badgeStatus = `<span style="color:#fbbf24;font-weight:700;font-size:0.75rem;font-family:var(--font-mono);">🔄 Não Atendeu</span>`;
        }} else if (d.classification === "HOT" || (d.interested || 0) > 0) {{
          badgeStatus = `<span style="color:#f87171;font-weight:700;font-size:0.75rem;font-family:var(--font-mono);">🔥 Interessado</span>`;
        }} else if ((d.calls_answered || 0) > 0) {{
          badgeStatus = `<span style="color:#34d399;font-weight:700;font-size:0.75rem;font-family:var(--font-mono);">📞 Atendido (${{d.calls_answered}}x)</span>`;
        }}

        const vendorColor = d.assigned_vendor === "bruce" ? "#fbbf24" : "#93c5fd";

        return `
          <div class="lead-mobile-card ${{isSel ? 'selected' : ''}}" onclick="selectLead('${{d.slug}}')">
            <div class="lmc-top">
              <div>
                <div style="display:flex;align-items:center;gap:6px;margin-bottom:2px;">
                  <span style="font-family:var(--font-mono);font-size:0.72rem;color:${{vendorColor}};font-weight:700;">${{d.assigned_vendor.toUpperCase()}} #${{String(d.vendor_rank).padStart(3, '0')}}</span>
                  <span class="badge-prio badge-prio-${{d.priority.toLowerCase()}}">${{d.priority}}</span>
                  <span style="font-family:var(--font-mono);font-size:0.72rem;color:var(--color-text-secondary);">${{d.score}} pts</span>
                </div>
                <div class="lmc-title">${{escapeHtml(d.company_name)}}</div>
                <div class="lmc-sub">${{escapeHtml(d.segment)}} · ${{escapeHtml(d.city)}}/${{escapeHtml(d.state)}}</div>
              </div>
              <div style="text-align:right;">
                ${{badgeStatus}}
              </div>
            </div>

            <div class="lmc-phone">
              📞 ${{(!d.whatsapp_e164 || d.phone === "Via Instagram Direct" || d.outreach_channel === "Instagram Direct") ? '<span style="background:rgba(225,48,108,0.2);border:1px solid #e1306c;color:#f43f5e;padding:2px 6px;border-radius:3px;font-size:0.72rem;font-weight:800;">📸 INSTAGRAM</span>' : escapeHtml(d.phone || "Sem telefone")}}
            </div>

            <!-- PRIMARY TOUCH ACTIONS (LIGAR CELULAR / LIGAR WHATSAPP) -->
            <div class="lmc-actions">
              <a href="${{phoneDigits ? ('tel:+' + phoneDigits) : '#'}}" class="btn-call-direct" style="justify-content:center;padding:0.7rem;font-size:0.88rem;" onclick="event.stopPropagation(); recordQuickCall('${{d.slug}}');">
                📞 Ligar Direto
              </a>
              <a href="https://wa.me/${{waDigits}}" target="_blank" rel="noopener" class="btn-wa-call" style="justify-content:center;padding:0.7rem;font-size:0.88rem;" onclick="event.stopPropagation(); recordQuickWaCall('${{d.slug}}');">
                📱 Ligar no WA
              </a>
            </div>

            <!-- SECONDARY ACTIONS -->
            <div class="lmc-secondary-actions">
              <button type="button" class="btn-top btn-top-gold" style="padding:0.35rem 0.65rem;font-size:0.75rem;" onclick="event.stopPropagation(); selectLead('${{d.slug}}'); switchMobileView('assistant');">
                💬 Ver Scripts
              </button>
              <button type="button" class="btn-top" style="padding:0.35rem 0.65rem;font-size:0.75rem;background:#25d366;color:#09090b;font-weight:700;border-color:#25d366;" onclick="event.stopPropagation(); sendWhatsAppForSlug('${{d.slug}}');">
                ⚡ Enviar WA
              </button>
              <a href="${{d.demo_url}}" target="_blank" rel="noopener" class="btn-top" style="padding:0.35rem 0.65rem;font-size:0.75rem;" onclick="event.stopPropagation();">
                🌐 Demo
              </a>
              <a href="${{d.instagram_url || ('https://www.instagram.com/' + (d.instagram_username || '') + '/')}}" target="_blank" rel="noopener" class="btn-top" style="padding:0.35rem 0.65rem;font-size:0.75rem;color:#f43f5e;" onclick="event.stopPropagation();">
                📸 IG
              </a>
              <button type="button" class="btn-top" style="padding:0.35rem 0.6rem;font-size:0.75rem;background:rgba(239,68,68,0.15);color:#fca5a5;border-color:rgba(239,68,68,0.3);" title="Excluir Contato Inválido" onclick="event.stopPropagation(); deleteLeadBySlug('${{d.slug}}', '${{escapeHtml(d.company_name)}}');">
                🗑️
              </button>
            </div>
          </div>
        `;
      }}).join("");
    }}

    function renderTable(leads) {{
      const tbody = document.getElementById("salesTableBody");
      tbody.innerHTML = leads.map(d => {{
        const isSel = selectedLead && selectedLead.slug === d.slug;
        const classBadge = `<span class="badge-${{d.classification.toLowerCase()}}">${{d.classification}}</span>`;
        const prioBadge = `<span class="badge-prio badge-prio-${{d.priority.toLowerCase()}}">${{d.priority}}</span>`;
        const vendorBadge = d.assigned_vendor === "bruce"
          ? `<span style="color:#fbbf24;font-weight:700;font-family:var(--font-mono);font-size:0.75rem;">BRUCE #${{String(d.vendor_rank).padStart(3, '0')}}</span>`
          : `<span style="color:#93c5fd;font-weight:700;font-family:var(--font-mono);font-size:0.75rem;">GABRIEL #${{String(d.vendor_rank).padStart(3, '0')}}</span>`;

        let statusCallBadge = "";
        if ((d.deal_closed || 0) > 0 || (d.deal_value || 0) > 0 || d.stage === "fechamento") {{
          statusCallBadge = `<span style="color:#10b981;font-weight:800;font-size:0.75rem;font-family:var(--font-mono);background:rgba(16,185,129,0.15);padding:0.18rem 0.45rem;border:1px solid rgba(16,185,129,0.4);border-radius:2px;">🤝 Venda Fechada (R$ ${{Number(d.deal_value || 1550).toLocaleString('pt-BR')}})</span>`;
        }} else if (!d.calls_made || d.calls_made === 0) {{
          statusCallBadge = `<span style="color:#9ca3af;font-size:0.75rem;font-family:var(--font-mono);">⏳ Pendente</span>`;
        }} else if (d.last_call_outcome === "no_answer" || (d.calls_made > 0 && d.calls_answered === 0)) {{
          statusCallBadge = `<span style="color:#fbbf24;font-weight:700;font-size:0.75rem;font-family:var(--font-mono);">🔄 Não Atendeu</span>`;
        }} else if (d.classification === "HOT" || (d.interested || 0) > 0) {{
          statusCallBadge = `<span style="color:#f87171;font-weight:700;font-size:0.75rem;font-family:var(--font-mono);">🔥 Interessado</span>`;
        }} else {{
          statusCallBadge = `<span style="color:#34d399;font-weight:700;font-size:0.75rem;font-family:var(--font-mono);">📞 Atendido (${{d.calls_answered}}x)</span>`;
        }}

        const instaCol = d.instagram_username
          ? `<a href="${{d.instagram_url || ('https://www.instagram.com/' + d.instagram_username + '/')}}" target="_blank" rel="noopener" style="color:#e1306c;font-family:var(--font-mono);font-size:0.78rem;font-weight:700;text-decoration:none;" onclick="event.stopPropagation()">@${{escapeHtml(d.instagram_username)}} ↗</a>`
          : `<span style="color:#6b7280;font-size:0.75rem;">-</span>`;

        return `
          <tr class="${{isSel ? 'selected-row' : ''}}" onclick="selectLead('${{d.slug}}')">
            <td class="tabular" style="color:var(--color-text-secondary);font-size:0.75rem;">#${{String(d.vendor_rank).padStart(3, '0')}}</td>
            <td>${{vendorBadge}}</td>
            <td>
              <strong style="font-size:0.95rem;font-family:var(--font-display);letter-spacing:0.04em;">${{escapeHtml(d.company_name)}}</strong>
              <div style="font-size:0.7rem;color:var(--color-text-secondary);">${{escapeHtml(d.segment)}}</div>
            </td>
            <td>${{instaCol}}</td>
            <td class="tabular" style="min-width:180px;">
              <div style="color:#10b981;font-weight:700;font-size:0.92rem;letter-spacing:0.02em;margin-bottom:4px;">
                ${{escapeHtml(d.phone || "Sem telefone")}}
              </div>
              <div style="display:flex;gap:4px;flex-wrap:wrap;">
                <a href="${{d.phone ? ('tel:+' + (d.phone).replace(/\D/g, '')) : '#'}}" class="btn-call-direct" onclick="event.stopPropagation(); recordQuickCall('${{d.slug}}');" title="Ligar Direto pelo Celular (Linha Telefônica)">
                  📞 Ligar
                </a>
                <a href="${{buildWhatsAppChatOrCallUrl(d)}}" target="_blank" rel="noopener" class="btn-wa-call" onclick="event.stopPropagation(); recordQuickWaCall('${{d.slug}}');" title="Ligar ou Chamar no WhatsApp sem Ban">
                  📱 Ligar WA
                </a>
              </div>
            </td>
            <td>${{escapeHtml(d.city)}} / ${{escapeHtml(d.state)}}</td>
            <td>${{prioBadge}} <span class="tabular" style="font-size:0.75rem;color:var(--color-text-secondary);">${{d.score}}</span></td>
            <td>${{statusCallBadge}}</td>
            <td>
              <div style="display:flex;gap:4px;align-items:center;">
                <button type="button" class="btn-top" style="padding:0.25rem 0.5rem;font-size:0.72rem;" onclick="event.stopPropagation(); selectLead('${{d.slug}}');">Atender</button>
                <button type="button" class="btn-top" style="padding:0.25rem 0.5rem;font-size:0.72rem;background:#25d366;color:#09090b;font-weight:700;border-color:#25d366;" title="Enviar WhatsApp 1-Clique com Mensagem e Demo Pronta" onclick="event.stopPropagation(); sendWhatsAppForSlug('${{d.slug}}');">⚡ Enviar WA</button>
                <button type="button" class="btn-top" style="padding:0.25rem 0.4rem;font-size:0.72rem;background:rgba(239,68,68,0.15);color:#fca5a5;border-color:rgba(239,68,68,0.3);" title="Excluir Contato Inválido" onclick="event.stopPropagation(); deleteLeadBySlug('${{d.slug}}', '${{escapeHtml(d.company_name)}}');">🗑️</button>
              </div>
            </td>
          </tr>
        `;
      }}).join("");
    }}

    function selectLead(slug) {{
      selectedLead = allLeads.find(x => x.slug === slug);
      if (!selectedLead) return;

      document.querySelectorAll("#salesTableBody tr").forEach(tr => tr.classList.remove("selected-row"));
      const rows = document.querySelectorAll("#salesTableBody tr");

      // Sidebar Data
      document.getElementById("sideCompanyName").textContent = selectedLead.company_name;
      document.getElementById("sideContactName").textContent = selectedLead.contact_name || "Diretoria / Sócio";
      document.getElementById("sideSegment").textContent = selectedLead.segment;
      document.getElementById("sidePhone").textContent = selectedLead.phone || "Sem telefone";
      document.getElementById("sidePrioTier").textContent = `Prio ${{selectedLead.priority}} (${{selectedLead.potential_tier.toUpperCase()}}) · ${{selectedLead.score}} pts`;
      document.getElementById("sideVendor").textContent = selectedLead.assigned_vendor.toUpperCase();
      document.getElementById("sideLastInteraction").textContent = selectedLead.last_interaction_at ? new Date(selectedLead.last_interaction_at).toLocaleString("pt-BR") : "Ainda não contatado";
      document.getElementById("sideNextAction").textContent = selectedLead.next_action || "Definir próxima ação";

      // Instagram Sidebar Card
      const instaUser = selectedLead.instagram_username || selectedLead.slug.replace(/-/g, "");
      const instaLink = selectedLead.instagram_url || `https://www.instagram.com/${{instaUser}}/`;
      const instaHandleEl = document.getElementById("sideInstagramHandle");
      instaHandleEl.textContent = `@${{instaUser}} ↗`;
      instaHandleEl.href = instaLink;
      document.getElementById("sideInstagramBtn").href = instaLink;
      document.getElementById("sideInstagramNote").textContent = `Loja em ${{selectedLead.city}}/${{selectedLead.state}}. Abra o Instagram da ${{selectedLead.company_name}} para checar os modelos em destaque antes de ligar.`;

      // Classification badge
      const badge = document.getElementById("sideClassificationBadge");
      badge.className = "badge-" + selectedLead.classification.toLowerCase();
      badge.textContent = selectedLead.classification;

      // Direct Links
      const phoneDigits = (selectedLead.phone || "").replace(/\\D/g, "");
      document.getElementById("btnCallLead").href = phoneDigits ? `tel:+${{phoneDigits}}` : "#";
      document.getElementById("btnOpenDemo").href = selectedLead.demo_url;

      syncScriptToStage(selectedLead.stage);
      renderActiveScript();
      loadLeadHistory(selectedLead.slug);

      // Mobile float bar synchronization
      const mNameEl = document.getElementById("mLeadName");
      if (mNameEl) mNameEl.textContent = selectedLead.company_name;
      const mPhoneEl = document.getElementById("mLeadPhone");
      if (mPhoneEl) mPhoneEl.textContent = selectedLead.phone || "Sem telefone";
      const mCallDirEl = document.getElementById("mBtnCallDirect");
      if (mCallDirEl) mCallDirEl.href = phoneDigits ? `tel:+${{phoneDigits}}` : "#";
      const mCallWaEl = document.getElementById("mBtnCallWa");
      const waClean = (selectedLead.whatsapp_e164 || selectedLead.phone || "").replace(/\D/g, "");
      if (mCallWaEl) mCallWaEl.href = waClean ? `https://wa.me/${{waClean}}` : "#";

      // Highlight selected mobile card if present
      document.querySelectorAll(".lead-mobile-card").forEach(c => c.classList.remove("selected"));
    }}

    function syncScriptToStage(stage) {{
      const map = {{
        "novo_lead": "script_1",
        "primeira_ligacao": "script_1",
        "decisor": "script_2",
        "apresentacao_demo": "script_3",
        "qualificacao": "script_4",
        "proposta": "script_6",
        "negociacao": "script_7",
        "fechamento": "script_4"
      }};
      const targetScript = map[stage] || "script_1";
      document.getElementById("scriptSelector").value = targetScript;
    }}

    function renderActiveScript() {{
      const scriptId = document.getElementById("scriptSelector").value;
      const text = renderScriptText(scriptId);
      document.getElementById("scriptDisplay").textContent = text;
    }}

    function renderScriptText(scriptId) {{
      if (!selectedLead) return "Selecione um lead";
      const sc = SCRIPTS[scriptId] || SCRIPTS["script_1"];
      const vendorName = selectedLead.assigned_vendor === "bruce" ? "Bruce" : "Gabriel";
      return sc.text
        .replace(/\\{{vendedor\\}}/g, vendorName)
        .replace(/\\{{empresa\\}}/g, selectedLead.company_name)
        .replace(/\\{{nome\\}}/g, selectedLead.contact_name || "Diretor")
        .replace(/\\{{demo_url\\}}/g, selectedLead.demo_url);
    }}

    
    function buildWhatsAppUrl(item) {{
      if (item.whatsapp_send_url) return item.whatsapp_send_url;
      const phoneClean = (item.whatsapp_e164 || item.phone || "").replace(/\D/g, "");
      const vendorName = item.assigned_vendor === "bruce" ? "Bruce" : "Gabriel";
      const msg = item.whatsapp_message || (
        `Olá, diretoria da *${{item.company_name}}*! Tudo bem? Aqui é ${{vendorName}}, da BRAG International.\n\n` +
        `Acompanhamos a presença de vocês e preparamos uma demonstração personalizada exclusiva do novo Showroom Digital da ${{item.company_name}}:\n\n` +
        `${{item.demo_url}}\n\nPodem abrir direto no celular para testar a experiência!`
      );
      return `https://wa.me/${{phoneClean}}?text=${{encodeURIComponent(msg)}}`;
    }}

    function sendWhatsAppForSlug(slug) {{
      const item = allLeads.find(x => x.slug === slug);
      if (!item) return;

      // 1. Abrir link do WhatsApp diretamente com mensagem formatada
      const targetUrl = buildWhatsAppUrl(item);
      window.open(targetUrl, "_blank", "noopener,noreferrer");

      // 2. Registrar contato enviado no histórico/local storage automaticamente
      item.calls_made = (item.calls_made || 0) + 1;
      item.last_interaction_at = new Date().toISOString();
      item.last_call_outcome = "whatsapp_sent";
      if (!item.stage || item.stage === "novo_lead") {{
        item.stage = "primeiro_contato_enviado";
      }}

      try {{
        const stored = JSON.parse(localStorage.getItem("brag_sales_interactions_v1") || "{{}}");
        stored[slug] = Object.assign(stored[slug] || {{}}, {{
          calls_made: item.calls_made,
          last_interaction_at: item.last_interaction_at,
          last_call_outcome: item.last_call_outcome,
          stage: item.stage
        }});
        localStorage.setItem("brag_sales_interactions_v1", JSON.stringify(stored));
      }} catch (e) {{}}

      // 3. Atualizar tabela e stats
      updateOutcomePillsCount();
      applyFilters();
      if (selectedLead && selectedLead.slug === slug) {{
        selectLead(slug);
      }}
    }}

    function sendWhatsAppForCurrentLead() {{
      if (!selectedLead) {{
        alert("Selecione um lead primeiro.");
        return;
      }}
      sendWhatsAppForSlug(selectedLead.slug);
    }}

    function copyMessageForSlug(slug) {{
      const item = allLeads.find(x => x.slug === slug);
      if (!item) return;
      const vendorName = item.assigned_vendor === "bruce" ? "Bruce" : "Gabriel";
      const msg = item.whatsapp_message || (
        `Olá, diretoria da *${{item.company_name}}*! Tudo bem? Aqui é ${{vendorName}}, da BRAG International.\n\n` +
        `Acompanhamos a presença de vocês e preparamos uma demonstração personalizada exclusiva do novo Showroom Digital da ${{item.company_name}}:\n\n` +
        `${{item.demo_url}}\n\nPodem abrir direto no celular para testar a experiência!`
      );
      navigator.clipboard.writeText(msg);
      alert(`Mensagem comercial pronta copiada para ${{item.company_name}}!`);
    }}

    function copyLeadMessage() {{
      if (!selectedLead) {{
        alert("Selecione um lead primeiro.");
        return;
      }}
      const msg = selectedLead.whatsapp_message || renderScriptText("script_mensagem");
      navigator.clipboard.writeText(msg);
      alert(`Mensagem pronta copiada para a área de transferência!\n\nLead: ${{selectedLead.company_name}}`);
    }}

    function copyActiveScript() {{
      const text = document.getElementById("scriptDisplay").textContent;
      navigator.clipboard.writeText(text);
      alert("Script copiado para a área de transferência!");
    }}

    async function handleStartCall() {{
      if (!selectedLead) return;
      openLogModal('general');
    }}

    async function loadLeadHistory(slug) {{
      const box = document.getElementById("leadHistoryBox");
      try {{
        let list = [];
        try {{
          const res = await fetch(`/api/sales/leads/${{slug}}/interactions`);
          if (res.ok) {{
            const data = await res.json();
            list = data.interactions || data;
          }}
        }} catch(e) {{}}

        // Local storage fallback history
        if (list.length === 0) {{
          const stored = JSON.parse(localStorage.getItem("brag_sales_interactions_v1") || "{{}}");
          if (stored[slug] && stored[slug].history) {{
            list = stored[slug].history;
          }}
        }}

        if (!list || list.length === 0) {{
          box.innerHTML = selectedLead.notes
            ? `<div style="color:#e5e7eb;"><strong>Última Resposta:</strong> ${{selectedLead.notes}}</div>`
            : "Nenhuma resposta anotada ainda.";
          return;
        }}

        box.innerHTML = list.map(item => `
          <div style="border-bottom:1px solid rgba(255,255,255,0.06);padding-bottom:4px;">
            <div style="display:flex;justify-content:space-between;color:var(--color-gold);font-weight:600;">
              <span>${{item.call_outcome ? item.call_outcome.toUpperCase() : 'LIGAÇÃO'}}</span>
              <span class="tabular" style="font-size:0.7rem;color:var(--color-text-secondary);">${{new Date(item.created_at).toLocaleString("pt-BR")}}</span>
            </div>
            <div style="color:#e5e7eb;margin-top:2px;font-style:italic;">"${{item.notes || 'Sem observações'}}"</div>
          </div>
        `).join("");
      }} catch (e) {{
        box.innerHTML = "Histórico registrado.";
      }}
    }}

    /* MODAL MANAGEMENT COM ANOTAÇÃO OBRIGATÓRIA */
    function openLogModal(mode) {{
      if (!selectedLead) {{
        alert("Selecione um cliente primeiro.");
        return;
      }}
      const modal = document.getElementById("logModal");
      document.getElementById("modalTitle").textContent = `Registrar Resposta da Ligação — ${{selectedLead.company_name}}`;
      document.getElementById("modalStage").value = selectedLead.stage;
      document.getElementById("modalClassification").value = selectedLead.classification;
      document.getElementById("modalNextAction").value = selectedLead.next_action || "";
      document.getElementById("modalNotes").value = "";
      document.getElementById("modalScheduledAt").value = "";
      document.getElementById("modalDealValue").value = "";

      if (mode === "hot") {{
        document.getElementById("modalClassification").value = "HOT";
        document.getElementById("modalCallOutcome").value = "interested";
        document.getElementById("modalStage").value = "qualificacao";
      }} else if (mode === "deal") {{
        document.getElementById("modalClassification").value = "HOT";
        document.getElementById("modalCallOutcome").value = "deal_closed";
        document.getElementById("modalStage").value = "fechamento";
        document.getElementById("groupDealValue").style.display = "block";
      }} else if (mode === "lost") {{
        document.getElementById("modalClassification").value = "LOST";
        document.getElementById("modalCallOutcome").value = "rejected";
        document.getElementById("modalStage").value = "perdido";
      }} else if (mode === "no_answer") {{
        document.getElementById("modalCallOutcome").value = "no_answer";
        document.getElementById("modalNextAction").value = "Retomar ligação em outro turno";
      }}

      modal.classList.add("open");
      document.getElementById("modalNotes").focus();
    }}

    function closeLogModal() {{
      document.getElementById("logModal").classList.remove("open");
    }}

    function syncOutcomeToStage() {{
      const outcome = document.getElementById("modalCallOutcome").value;
      const groupVal = document.getElementById("groupDealValue");
      if (outcome === "deal_closed") {{
        groupVal.style.display = "block";
        document.getElementById("modalStage").value = "fechamento";
        document.getElementById("modalClassification").value = "HOT";
      }} else {{
        groupVal.style.display = "none";
        if (outcome === "answered") {{
          document.getElementById("modalStage").value = "primeira_ligacao";
        }} else if (outcome === "interested") {{
          document.getElementById("modalStage").value = "qualificacao";
          document.getElementById("modalClassification").value = "HOT";
        }} else if (outcome === "proposal_sent") {{
          document.getElementById("modalStage").value = "proposta";
          document.getElementById("modalClassification").value = "HOT";
        }} else if (outcome === "rejected") {{
          document.getElementById("modalStage").value = "perdido";
          document.getElementById("modalClassification").value = "LOST";
        }} else if (outcome === "no_answer") {{
          document.getElementById("modalNextAction").value = "Retomar ligação em novo turno";
        }}
      }}
    }}

    async function submitInteraction(e) {{
      e.preventDefault();
      if (!selectedLead) return;

      const outcome = document.getElementById("modalCallOutcome").value;
      const stage = document.getElementById("modalStage").value;
      const classification = document.getElementById("modalClassification").value;
      const nextAction = document.getElementById("modalNextAction").value.trim();
      const scheduledAt = document.getElementById("modalScheduledAt").value;
      const notes = document.getElementById("modalNotes").value.trim();
      const dealVal = document.getElementById("modalDealValue").value;

      // REGRA: Anotação é OBRIGATÓRIA
      if (!notes) {{
        alert("REGRA OPERACIONAL BRAG: É obrigatório anotar a resposta da ligação antes de salvar!");
        document.getElementById("modalNotes").focus();
        return;
      }}

      // REGRA: HOT e NÃO ATENDEU exigem próxima ação para recall
      if ((classification === "HOT" || outcome === "no_answer") && !nextAction) {{
        alert("Atenção: Defina a próxima ação para garantir o retorno deste lead!");
        document.getElementById("modalNextAction").focus();
        return;
      }}

      // Update client-side lead immediately
      selectedLead.calls_made = (selectedLead.calls_made || 0) + 1;
      if (outcome !== "no_answer") {{
        selectedLead.calls_answered = (selectedLead.calls_answered || 0) + 1;
      }}
      selectedLead.last_call_outcome = outcome;
      selectedLead.stage = stage;
      selectedLead.classification = classification;
      selectedLead.next_action = nextAction;
      selectedLead.notes = notes;
      selectedLead.last_interaction_at = new Date().toISOString();
      if (scheduledAt) selectedLead.scheduled_callback_at = scheduledAt;
      if (dealVal) selectedLead.deal_value = parseFloat(dealVal);

      // Persist locally in LocalStorage (permite persistência mesmo em Vercel estático)
      try {{
        const stored = JSON.parse(localStorage.getItem("brag_sales_interactions_v1") || "{{}}");
        if (!stored[selectedLead.slug]) stored[selectedLead.slug] = {{history: []}};
        stored[selectedLead.slug].calls_made = selectedLead.calls_made;
        stored[selectedLead.slug].calls_answered = selectedLead.calls_answered;
        stored[selectedLead.slug].last_call_outcome = outcome;
        stored[selectedLead.slug].last_interaction_at = selectedLead.last_interaction_at;
        stored[selectedLead.slug].classification = classification;
        stored[selectedLead.slug].stage = stage;
        stored[selectedLead.slug].notes = notes;
        stored[selectedLead.slug].next_action = nextAction;
        stored[selectedLead.slug].scheduled_callback_at = scheduledAt;
        stored[selectedLead.slug].history.unshift({{
          created_at: new Date().toISOString(),
          call_outcome: outcome,
          notes: notes,
          stage: stage
        }});
        localStorage.setItem("brag_sales_interactions_v1", JSON.stringify(stored));
      }} catch (e) {{}}

      // Try sending to backend server if available
      try {{
        await fetch("/api/sales/interaction", {{
          method: "POST",
          headers: {{"Content-Type": "application/json"}},
          body: JSON.stringify({{
            slug: selectedLead.slug,
            vendor: selectedLead.assigned_vendor,
            interaction_type: outcome === "deal_closed" ? "deal_closed" : "call",
            script_used: document.getElementById("scriptSelector").value,
            call_outcome: outcome,
            notes: notes,
            next_action: nextAction,
            scheduled_at: scheduledAt,
            new_classification: classification,
            new_stage: stage,
            deal_value: dealVal ? parseFloat(dealVal) : null
          }})
        }});
      }} catch (err) {{}}

      closeLogModal();
      globalStats = {{
        bruce: computeVendorStats(allLeads.filter(x => x.assigned_vendor === "bruce")),
        gabriel: computeVendorStats(allLeads.filter(x => x.assigned_vendor === "gabriel")),
        general: computeVendorStats(allLeads)
      }};
      renderStats();
      updateOutcomePillsCount();
      applyFilters();
      selectLead(selectedLead.slug);
    }}

    async function triggerRedistribute() {{
      if (!confirm("Deseja re-executar a distribuição proporcional das demonstrações entre Bruce e Gabriel?")) return;
      try {{
        const res = await fetch("/api/sales/distribute", {{method: "POST"}});
        if (res.ok) {{
          alert("Distribuição 229/229 realizada com sucesso!");
          await loadData();
        }}
      }} catch (e) {{
        alert("Erro ao redistribuir: " + e);
      }}
    }}

    function escapeHtml(str) {{
      if (!str) return "";
      return String(str)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
    }}

    // Boot
    loadData();
  </script>

  <!-- MODAL: AGENDAR REUNIÃO COM CLIENTE -->
  <div id="scheduleMeetingModal" class="modal-backdrop" onclick="if(event.target===this) closeScheduleMeetingModal()">
    <div class="modal-box" style="max-width:38rem;">
      <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--border-subtle);padding-bottom:0.75rem;margin-bottom:1rem;">
        <h3 id="scheduleMeetingTitle" style="font-family:var(--font-display);font-size:1.35rem;text-transform:uppercase;color:var(--color-gold);">
          📅 Agendar Reunião Comercial
        </h3>
        <button type="button" class="btn-top" onclick="closeScheduleMeetingModal()">✕</button>
      </div>

      <form id="scheduleMeetingForm" onsubmit="submitScheduledMeeting(event)">
        <div class="form-group">
          <label class="form-label">Cliente / Empresa</label>
          <input type="text" id="schMeetingCompany" class="form-control" readonly style="opacity:0.85;color:#ffffff;font-weight:700;" />
        </div>

        <div class="form-group" style="display:grid;grid-template-columns:1fr 1fr;gap:0.75rem;">
          <div>
            <label class="form-label">Data e Hora da Reunião (Obrigatório)</label>
            <input type="datetime-local" id="schMeetingDatetime" class="form-control" required />
          </div>
          <div>
            <label class="form-label">Responsável / Decisor</label>
            <input type="text" id="schMeetingContact" class="form-control" placeholder="Nome do sócio / decisor" />
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">Link da Reunião (Google Meet / Zoom ou WhatsApp Vídeo)</label>
          <input type="url" id="schMeetingLink" class="form-control" placeholder="https://meet.google.com/abc-defg-hij ou deixe em branco para WhatsApp" />
        </div>

        <div class="form-group">
          <label class="form-label">Pauta / Observações da Reunião</label>
          <textarea id="schMeetingNotes" class="form-control" rows="3" placeholder="Ex: Cliente tem interesse no showroom para carros blindados. Apresentar filtro mobile e proposta de R$ 1.500."></textarea>
        </div>

        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:1.25rem;">
          <button type="button" class="btn-top" onclick="closeScheduleMeetingModal()">Cancelar</button>
          <div style="display:flex;gap:0.5rem;">
            <button type="submit" class="btn-top btn-top-gold" style="font-weight:700;">
              💾 Confirmar e Salvar Reunião na Agenda
            </button>
          </div>
        </div>
      </form>
    </div>
  </div>

  <!-- MODAL: PAINEL GERAL DA AGENDA DE REUNIÕES -->
  <div id="agendaModal" class="modal-backdrop" onclick="if(event.target===this) closeAgendaModal()">
    <div class="modal-box" style="max-width:68rem;max-height:90vh;overflow-y:auto;">
      <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--border-subtle);padding-bottom:0.75rem;margin-bottom:1rem;">
        <div>
          <div class="eyebrow" style="font-size:0.78rem;">BRAG INTERNATIONAL · GESTÃO DE REUNIÕES COMERCIAIS</div>
          <h2 style="font-family:var(--font-display);font-size:1.6rem;text-transform:uppercase;color:#ffffff;margin-top:2px;">
            📅 Agenda de Reuniões com Decisores
          </h2>
        </div>
        <div style="display:flex;gap:0.5rem;align-items:center;">
          <button type="button" class="btn-top btn-top-gold" onclick="exportAgendaToCsv()">
            📥 Exportar Agenda (.CSV)
          </button>
          <button type="button" class="btn-top" onclick="closeAgendaModal()">✕ Fechar</button>
        </div>
      </div>

      <div style="display:grid;grid-template-columns:repeat(auto-fit, minmax(180px, 1fr));gap:0.75rem;margin-bottom:1rem;">
        <div class="kpi-card" style="padding:0.75rem 1rem;">
          <span class="kpi-card-title">Total Agendadas</span>
          <span class="kpi-card-value" id="agendaKpiTotal" style="color:var(--color-gold);">0</span>
          <span class="kpi-card-sub">Toparam reunião</span>
        </div>
        <div class="kpi-card" style="padding:0.75rem 1rem;">
          <span class="kpi-card-title">Carteira Bruce</span>
          <span class="kpi-card-value" id="agendaKpiBruce" style="color:#fbbf24;">0</span>
          <span class="kpi-card-sub">Reuniões marcadas</span>
        </div>
        <div class="kpi-card" style="padding:0.75rem 1rem;">
          <span class="kpi-card-title">Carteira Gabriel</span>
          <span class="kpi-card-value" id="agendaKpiGabriel" style="color:#93c5fd;">0</span>
          <span class="kpi-card-sub">Reuniões marcadas</span>
        </div>
        <div class="kpi-card" style="padding:0.75rem 1rem;">
          <span class="kpi-card-title">Próxima Reunião</span>
          <span class="kpi-card-value" id="agendaKpiNext" style="font-size:1.05rem;color:#34d399;">Nenhuma</span>
          <span class="kpi-card-sub">Horário mais próximo</span>
        </div>
      </div>

      <div style="margin-bottom:0.75rem;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;">
        <input type="text" id="agendaSearch" class="form-control" style="max-width:20rem;" placeholder="Buscar na agenda por empresa, contato ou cidade..." oninput="renderAgendaTable()" />
        <div style="display:flex;gap:0.5rem;">
          <button type="button" class="btn-top" id="agendaFilterAll" onclick="setAgendaVendorFilter('all')">Todas</button>
          <button type="button" class="btn-top" id="agendaFilterBruce" onclick="setAgendaVendorFilter('bruce')">Bruce</button>
          <button type="button" class="btn-top" id="agendaFilterGabriel" onclick="setAgendaVendorFilter('gabriel')">Gabriel</button>
        </div>
      </div>

      <div style="overflow-x:auto;">
        <table style="width:100%;border-collapse:collapse;font-size:0.84rem;">
          <thead>
            <tr style="border-bottom:1px solid var(--border-subtle);text-align:left;color:var(--color-text-secondary);font-family:var(--font-mono);font-size:0.72rem;text-transform:uppercase;">
              <th style="padding:0.5rem;">Data &amp; Hora</th>
              <th style="padding:0.5rem;">Vendedor</th>
              <th style="padding:0.5rem;">Empresa &amp; Contato</th>
              <th style="padding:0.5rem;">Telefone / WhatsApp</th>
              <th style="padding:0.5rem;">Pauta / Observação</th>
              <th style="padding:0.5rem;text-align:right;">Ações Rápidas</th>
            </tr>
          </thead>
          <tbody id="agendaTableBody">
            <!-- Dinâmico -->
          </tbody>
        </table>
      </div>

      <div id="agendaEmptyNotice" style="display:none;text-align:center;padding:2.5rem 1rem;color:var(--color-text-secondary);">
        Nenhuma reunião agendada no momento. Use o botão <strong>"📅 Agendar Reunião"</strong> na barra lateral de qualquer lead que aceitou conversar!
      </div>
    </div>
  </div>


  <!-- FLOATING CALL BAR FOR MOBILE -->
  <div id="mobileFloatBar" class="mobile-float-bar">
    <div class="mobile-float-inner">
      <div class="mobile-float-leadinfo">
        <div>
          <strong id="mLeadName" style="color:var(--color-gold);font-family:var(--font-display);font-size:1.1rem;text-transform:uppercase;">Selecione um cliente</strong>
          <span id="mLeadPhone" style="margin-left:8px;font-family:var(--font-mono);color:#34d399;font-size:0.88rem;">-</span>
        </div>
        <button type="button" class="btn-top" style="padding:0.2rem 0.5rem;font-size:0.72rem;" onclick="openLogModal('general')">
          📝 Anotar
        </button>
      </div>
      <div class="mobile-float-actions">
        <a id="mBtnCallDirect" href="#" class="btn-call-direct" style="justify-content:center;padding:0.65rem 0.35rem;font-size:0.82rem;" onclick="recordQuickCall(selectedLead?.slug)">
          📞 Ligar
        </a>
        <a id="mBtnCallWa" href="#" target="_blank" rel="noopener" class="btn-wa-call" style="justify-content:center;padding:0.65rem 0.35rem;font-size:0.82rem;" onclick="recordQuickWaCall(selectedLead?.slug)">
          📱 Ligar WA
        </a>
        <button type="button" id="mBtnSendWa" class="btn-top btn-top-gold" style="justify-content:center;padding:0.65rem 0.35rem;font-size:0.82rem;" onclick="sendWhatsAppForCurrentLead()">
          ⚡ Enviar
        </button>
        <button type="button" class="btn-top" style="justify-content:center;padding:0.65rem 0.35rem;font-size:0.82rem;background:#27272a;color:#ffffff;" onclick="switchMobileView('assistant')">
          💬 Script
        </button>
      </div>
    </div>
  </div>


  <!-- MODAL: CORRIGIR / EDITAR INSTAGRAM E DADOS DO LEAD -->
  <div id="editInstagramModal" class="modal-backdrop" onclick="if(event.target===this) closeEditInstagramModal()">
    <div class="modal-box" style="max-width:32rem;">
      <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--border-subtle);padding-bottom:0.75rem;margin-bottom:1rem;">
        <h3 style="font-family:var(--font-display);font-size:1.3rem;text-transform:uppercase;color:#f43f5e;">
          📸 Corrigir Instagram do Lead
        </h3>
        <button type="button" class="btn-top" onclick="closeEditInstagramModal()">✕</button>
      </div>

      <form onsubmit="saveInstagramCorrection(event)">
        <div class="form-group">
          <label class="form-label">Nome da Empresa</label>
          <input type="text" id="editLeadName" class="form-control" readonly style="opacity:0.85;color:#ffffff;" />
        </div>

        <div class="form-group">
          <label class="form-label">Usuário Correto do Instagram (Sem @)</label>
          <div style="display:flex;align-items:center;background:#09090b;border:1px solid var(--border-subtle);padding:0 0.5rem;">
            <span style="color:#f43f5e;font-weight:700;">@</span>
            <input type="text" id="editLeadInstagram" class="form-control" style="border:none;background:transparent;" placeholder="perfil_oficial" required />
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">Telefone / WhatsApp</label>
          <input type="text" id="editLeadPhone" class="form-control" placeholder="(00) 00000-0000" />
        </div>

        <div style="display:flex;justify-content:space-between;margin-top:1.25rem;">
          <button type="button" class="btn-top" onclick="closeEditInstagramModal()">Cancelar</button>
          <button type="submit" class="btn-top btn-top-gold" style="font-weight:700;">
            💾 Salvar Correção
          </button>
        </div>
      </form>
    </div>
  </div>

</body>
</html>"""

if __name__ == "__main__":
    out_file = Path("D:/app/brag-lead-hunter/demos/sales.html")
    out_file.write_text(render_sales_module_html(), encoding="utf-8")
    print(f"Generated sales module at {out_file} ({out_file.stat().st_size} bytes)!")

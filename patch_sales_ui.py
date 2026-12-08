import re

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. ADD CSS FOR KANBAN AND ADVANCED ORGANIZATION CONTROLS
kanban_css = """
    /* === CRM VISUAL ORGANIZATION & KANBAN STYLES === */
    .view-switcher-bar {
      display: flex;
      align-items: center;
      gap: 6px;
      background: #0d0d12;
      border: 1px solid var(--border-subtle);
      padding: 4px;
      border-radius: 4px;
    }
    .view-btn {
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
    }
    .view-btn:hover {
      color: #ffffff;
      background: rgba(255, 255, 255, 0.05);
    }
    .view-btn.active {
      background: #ffffff;
      color: #09090b;
      font-weight: 800;
      border-color: #ffffff;
    }

    /* KANBAN BOARD */
    .kanban-board-container {
      display: none;
      width: 100%;
      overflow-x: auto;
      padding-bottom: 1.5rem;
      margin-bottom: 1.5rem;
    }
    .kanban-columns {
      display: flex;
      gap: 1rem;
      align-items: flex-start;
      min-width: 1350px;
    }
    .kanban-col {
      flex: 1;
      min-width: 260px;
      max-width: 310px;
      background: #111116;
      border: 1px solid var(--border-subtle);
      border-radius: 6px;
      display: flex;
      flex-direction: column;
      max-height: 82vh;
    }
    .kanban-col-header {
      padding: 0.85rem 1rem;
      border-bottom: 1px solid var(--border-subtle);
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: #16161c;
      border-top-left-radius: 5px;
      border-top-right-radius: 5px;
    }
    .kanban-col-title {
      font-family: var(--font-display);
      font-size: 0.92rem;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .kanban-col-count {
      background: rgba(255, 255, 255, 0.1);
      color: #ffffff;
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      padding: 2px 7px;
      border-radius: 10px;
    }
    .kanban-col-cards {
      padding: 0.75rem;
      display: flex;
      flex-direction: column;
      gap: 0.65rem;
      overflow-y: auto;
      flex: 1;
    }
    .kanban-card {
      background: #16161c;
      border: 1px solid rgba(255, 255, 255, 0.07);
      border-radius: 4px;
      padding: 0.85rem;
      cursor: pointer;
      transition: all 0.15s ease;
      position: relative;
    }
    .kanban-card:hover {
      border-color: rgba(223, 184, 88, 0.5);
      background: #1b1b22;
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
    }
    .kanban-card.selected {
      border-color: var(--color-gold);
      background: rgba(223, 184, 88, 0.06);
      box-shadow: 0 0 0 1px var(--color-gold);
    }
    .kanban-card-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 6px;
    }
    .kanban-card-title {
      font-family: var(--font-display);
      font-size: 1rem;
      font-weight: 700;
      color: #ffffff;
      line-height: 1.25;
      margin-bottom: 3px;
    }
    .kanban-card-sub {
      font-size: 0.72rem;
      color: var(--color-text-secondary);
      margin-bottom: 8px;
    }
    .kanban-card-phone {
      font-family: var(--font-mono);
      font-size: 0.85rem;
      font-weight: 700;
      color: #10b981;
      margin-bottom: 8px;
    }
    .kanban-card-footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-top: 6px;
      border-top: 1px solid rgba(255, 255, 255, 0.05);
      font-size: 0.72rem;
    }

    /* SEGMENT PILLS BAR */
    .segment-filter-bar {
      display: flex;
      align-items: center;
      gap: 6px;
      overflow-x: auto;
      padding: 6px 0;
      margin-bottom: 0.75rem;
    }
    .seg-pill-btn {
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
    }
    .seg-pill-btn:hover {
      background: #181822;
      color: #ffffff;
      border-color: rgba(255, 255, 255, 0.2);
    }
    .seg-pill-btn.active {
      background: rgba(223, 184, 88, 0.15);
      border-color: var(--color-gold);
      color: var(--color-gold);
      font-weight: 800;
    }
"""

# Insert CSS before </style>
style_end_pos = code.find('</style>')
if style_end_pos != -1:
    code = code[:style_end_pos] + kanban_css + "\n" + code[style_end_pos:]
    print("Inserted kanban CSS successfully.")

# 2. UPDATE THE TOOLBAR: ADD SEGMENT PILLS, SORT SELECTOR, AND VIEW SWITCHER (TABELA / KANBAN)
old_toolbar_regex = re.compile(r'<!-- 4\. TOOLBAR FILTERS -->.*?Mostrando <strong id="filterCount"[^>]*>0</strong> leads na visualização\s*</div>\s*</div>', re.DOTALL)

new_toolbar = """<!-- 4. TOOLBAR & ADVANCED CRM CONTROLS -->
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
    </div>"""

code, n = old_toolbar_regex.subn(new_toolbar, code)
print(f"Replaced toolbar: {n} match(es)")

# 3. ADD KANBAN CONTAINER & MOBILE CONTAINER INSIDE WORKSPACE
old_workspace_start = '<div class="sales-workspace">\n      <!-- LEADS TABLE -->'
new_workspace_start = """<!-- VISÃO KANBAN DO FUNIL (ORGANIZAÇÃO VISUAL COMPLETA) -->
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
      <!-- LEADS TABLE -->"""

code = code.replace(old_workspace_start, new_workspace_start)
print("Inserted Kanban Board Container into HTML.")

# Ensure mobileCardsContainer exists in the DOM right after table
old_table_container = """      <!-- LEADS TABLE -->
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
      </div>"""

new_table_container = """      <!-- LEADS TABLE -->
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
      <div class="mobile-cards-container" id="mobileCardsContainer"></div>"""

code = code.replace(old_table_container, new_table_container)
print("Ensured mobileCardsContainer in workspace.")

# 4. JAVASCRIPT: IMPLEMENT switchMainView, setSegmentFilter, renderKanbanBoard, AND ENHANCE applyFilters
js_insert = """
    let currentMainView = "table"; // "table" or "kanban"
    let currentSegmentFilter = "all";

    function switchMainView(view) {
      currentMainView = view;
      const btnTable = document.getElementById("btnViewTable");
      const btnKanban = document.getElementById("btnViewKanban");
      const tableCont = document.querySelector(".leads-table-container");
      const kanbanCont = document.getElementById("kanbanBoardContainer");

      if (view === "table") {
        btnTable.classList.add("active");
        btnKanban.classList.remove("active");
        if (tableCont) tableCont.style.display = "";
        if (kanbanCont) kanbanCont.style.display = "none";
      } else {
        btnTable.classList.remove("active");
        btnKanban.classList.add("active");
        if (tableCont) tableCont.style.display = "none";
        if (kanbanCont) kanbanCont.style.display = "block";
      }
      applyFilters();
    }

    function setSegmentFilter(seg) {
      currentSegmentFilter = seg;
      ["All", "Nautica", "Multimarcas", "Supercars", "Blindados"].forEach(name => {
        const btn = document.getElementById("seg" + name);
        if (btn) {
          if (name.toLowerCase() === seg.toLowerCase()) {
            btn.classList.add("active");
          } else {
            btn.classList.remove("active");
          }
        }
      });
      applyFilters();
    }

    function updateSegmentCounts() {
      const activeList = currentVendorView === "general" 
        ? allLeads 
        : allLeads.filter(x => x.assigned_vendor === currentVendorView);

      let cNautica = 0, cMulti = 0, cSuper = 0, cBlind = 0;
      activeList.forEach(d => {
        const seg = (d.segment || "").toLowerCase();
        if (seg.includes("náutica") || seg.includes("nautica") || seg.includes("marina") || seg.includes("lancha")) cNautica++;
        else if (seg.includes("superesportivo") || seg.includes("luxo")) cSuper++;
        else if (seg.includes("blindad")) cBlind++;
        else cMulti++;
      });

      const elN = document.getElementById("countSegNautica");
      const elM = document.getElementById("countSegMultimarcas");
      const elS = document.getElementById("countSegSupercars");
      const elB = document.getElementById("countSegBlindados");
      if (elN) elN.textContent = cNautica;
      if (elM) elM.textContent = cMulti;
      if (elS) elS.textContent = cSuper;
      if (elB) elB.textContent = cBlind;
    }

    function renderKanbanBoard(leads) {
      const colNew = document.getElementById("kColNew");
      const colApp = document.getElementById("kColApproached");
      const colInt = document.getElementById("kColInterested");
      const colMtg = document.getElementById("kColMeeting");
      const colWon = document.getElementById("kColWon");
      const colLost = document.getElementById("kColLost");

      if (!colNew) return;

      const buckets = {
        new: [],
        approached: [],
        interested: [],
        meeting: [],
        won: [],
        lost: []
      };

      leads.forEach(d => {
        if ((d.deal_closed || 0) > 0 || (d.deal_value || 0) > 0 || d.stage === "fechamento") {
          buckets.won.push(d);
        } else if (d.classification === "LOST" || d.stage === "perdido" || d.last_call_outcome === "already_has_website") {
          buckets.lost.push(d);
        } else if (!!d.meeting_scheduled_at || d.stage === "reuniao_agendada" || d.last_call_outcome === "meeting_set") {
          buckets.meeting.push(d);
        } else if (d.classification === "HOT" || (d.interested || 0) > 0 || d.stage === "qualificacao" || d.stage === "proposta" || d.stage === "negociacao") {
          buckets.interested.push(d);
        } else if ((d.calls_made || 0) > 0) {
          buckets.approached.push(d);
        } else {
          buckets.new.push(d);
        }
      });

      // Update counters
      document.getElementById("kCountNew").textContent = buckets.new.length;
      document.getElementById("kCountApproached").textContent = buckets.approached.length;
      document.getElementById("kCountInterested").textContent = buckets.interested.length;
      document.getElementById("kCountMeeting").textContent = buckets.meeting.length;
      document.getElementById("kCountWon").textContent = buckets.won.length;
      document.getElementById("kCountLost").textContent = buckets.lost.length;

      const renderCards = (list) => {
        if (list.length === 0) {
          return '<div style="text-align:center;padding:1.5rem;font-size:0.75rem;color:var(--color-text-secondary);">Nenhum lead nesta etapa.</div>';
        }
        return list.map(d => {
          const isSel = selectedLead && selectedLead.slug === d.slug;
          const vendorColor = d.assigned_vendor === "bruce" ? "#fbbf24" : "#93c5fd";
          const phoneDigits = (d.phone || "").replace(/\\D/g, "");
          const waDigits = (d.whatsapp_e164 || d.phone || "").replace(/\\D/g, "");

          return `
            <div class="kanban-card ${isSel ? 'selected' : ''}" onclick="selectLead('${d.slug}')">
              <div class="kanban-card-top">
                <span style="font-family:var(--font-mono);font-size:0.72rem;color:${vendorColor};font-weight:700;">
                  ${d.assigned_vendor.toUpperCase()} #${String(d.vendor_rank).padStart(3, '0')}
                </span>
                <span class="badge-prio badge-prio-${d.priority.toLowerCase()}">${d.priority}</span>
              </div>
              <div class="kanban-card-title">${escapeHtml(d.company_name)}</div>
              <div class="kanban-card-sub">${escapeHtml(d.city || '')}/${escapeHtml(d.state || '')} · ${escapeHtml(d.segment || '')}</div>
              <div class="kanban-card-phone">📞 ${escapeHtml(d.phone || 'Sem telefone')}</div>
              
              <div style="display:flex;gap:4px;margin-bottom:8px;">
                <a href="${phoneDigits ? ('tel:+' + phoneDigits) : '#'}" class="btn-call-direct" style="padding:0.25rem 0.5rem;font-size:0.72rem;" onclick="event.stopPropagation(); recordQuickCall('${d.slug}');">
                  📞 Ligar
                </a>
                <a href="https://wa.me/${waDigits}" target="_blank" rel="noopener" class="btn-wa-call" style="padding:0.25rem 0.5rem;font-size:0.72rem;" onclick="event.stopPropagation(); recordQuickWaCall('${d.slug}');">
                  📱 WA
                </a>
                <button type="button" class="btn-top" style="padding:0.25rem 0.5rem;font-size:0.72rem;" onclick="event.stopPropagation(); sendWhatsAppForSlug('${d.slug}');">
                  ⚡ 1-Clique
                </button>
              </div>

              <div class="kanban-card-footer">
                <span style="font-family:var(--font-mono);color:var(--color-text-secondary);">Score: ${d.score}</span>
                ${d.instagram_username ? `<a href="${d.instagram_url || ('https://www.instagram.com/' + d.instagram_username + '/')}" target="_blank" rel="noopener" style="color:#e1306c;font-weight:700;text-decoration:none;" onclick="event.stopPropagation()">@${escapeHtml(d.instagram_username)}</a>` : ''}
              </div>
            </div>
          `;
        }).join("");
      };

      colNew.innerHTML = renderCards(buckets.new);
      colApp.innerHTML = renderCards(buckets.approached);
      colInt.innerHTML = renderCards(buckets.interested);
      colMtg.innerHTML = renderCards(buckets.meeting);
      colWon.innerHTML = renderCards(buckets.won);
      colLost.innerHTML = renderCards(buckets.lost);
    }
"""

# Insert js_insert right before function applyFilters()
code = code.replace("function applyFilters() {", js_insert + "\n    function applyFilters() {")

# Update applyFilters body to handle sorting, segment filtering, and rendering Kanban
old_apply_filters = """function applyFilters() {{
      const q = (document.getElementById("salesSearch").value || "").toLowerCase().trim();
      const prio = document.getElementById("filterPriority").value;
      const classif = document.getElementById("filterClassification").value;
      const stage = document.getElementById("filterStage").value;

      const filtered = allLeads.filter(d => {{
        if (currentVendorView !== "general" && d.assigned_vendor !== currentVendorView) return false;
        if (prio !== "all" && d.priority !== prio) return false;
        if (classif !== "all" && d.classification !== classif) return false;
        if (stage !== "all" && d.stage !== stage) return false;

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

      document.getElementById("filterCount").textContent = filtered.length;
      renderTable(filtered);
      renderMobileCards(filtered);

      if (filtered.length > 0) {{
        if (!selectedLead || !filtered.find(x => x.slug === selectedLead.slug)) {{
          selectLead(filtered[0].slug);
        }}
      }}
    }}"""

new_apply_filters = """function applyFilters() {{
      const q = (document.getElementById("salesSearch") ? document.getElementById("salesSearch").value : "").toLowerCase().trim();
      const prio = document.getElementById("filterPriority") ? document.getElementById("filterPriority").value : "all";
      const classif = document.getElementById("filterClassification") ? document.getElementById("filterClassification").value : "all";
      const stage = document.getElementById("filterStage") ? document.getElementById("filterStage").value : "all";
      const sortOpt = document.getElementById("filterSort") ? document.getElementById("filterSort").value : "rank_asc";

      updateSegmentCounts();

      let filtered = allLeads.filter(d => {{
        if (currentVendorView !== "general" && d.assigned_vendor !== currentVendorView) return false;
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
    }}"""

code = code.replace(old_apply_filters, new_apply_filters)
print("Updated applyFilters implementation.")

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Saved updated sales_ui.py successfully.")

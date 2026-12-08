with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Add Instagram Tab button in partner-switcher
old_general_tab = '''<button type="button" id="tabBtnGeneral" class="partner-tab" onclick="setVendorView('general')">'''
ig_tab = '''<button type="button" id="tabBtnInstagram" class="partner-tab" onclick="setVendorView('instagram')" style="border-color:rgba(225,48,108,0.4);">
        <span class="partner-tab-kicker" style="color:#f43f5e;">OUTREACH VIA DIRECT</span>
        <span class="partner-tab-title">📸 Fila Instagram (<span id="igTabCount">0</span>)</span>
        <div class="partner-tab-meta">
          <span id="igMetaCalls">Sem WhatsApp · Abordar no IG</span>
          <span style="color:#f43f5e;">Direct + Demo</span>
        </div>
      </button>

      <button type="button" id="tabBtnGeneral" class="partner-tab" onclick="setVendorView('general')">'''

assert old_general_tab in code, "tabBtnGeneral not found"
code = code.replace(old_general_tab, ig_tab, 1)

# 2. Update setVendorView
old_set_vendor = '''document.getElementById("tabBtnGeneral").className = "partner-tab" + (view === "general" ? " active-general" : "");'''
new_set_vendor = '''document.getElementById("tabBtnGeneral").className = "partner-tab" + (view === "general" ? " active-general" : "");
      const igTabBtn = document.getElementById("tabBtnInstagram");
      if (igTabBtn) igTabBtn.className = "partner-tab" + (view === "instagram" ? " active-bruce" : "");'''
assert old_set_vendor in code, "old_set_vendor not found"
code = code.replace(old_set_vendor, new_set_vendor, 1)

# 3. Update applyFilters to filter by Instagram Direct when currentVendorView === "instagram"
old_vendor_filter = '''if (currentVendorView !== "general" && d.assigned_vendor !== currentVendorView) return false;'''
new_vendor_filter = '''const isIgOnly = !d.whatsapp_e164 || d.phone === "Via Instagram Direct" || d.outreach_channel === "Instagram Direct";
        if (currentVendorView === "instagram") {{
          if (!isIgOnly) return false;
        }} else if (currentVendorView !== "general" && d.assigned_vendor !== currentVendorView) {{
          return false;
        }}'''
assert old_vendor_filter in code, "old_vendor_filter not found"
code = code.replace(old_vendor_filter, new_vendor_filter, 1)

# 4. Update igTabCount inside updateSegmentCounts
old_seg_counts = '''const activeList = currentVendorView === "general"'''
new_seg_counts = '''const igOnlyTotal = allLeads.filter(d => !d.whatsapp_e164 || d.phone === "Via Instagram Direct" || d.outreach_channel === "Instagram Direct").length;
      const igCountEl = document.getElementById("igTabCount");
      if (igCountEl) igCountEl.textContent = igOnlyTotal;

      const activeList = currentVendorView === "general" || currentVendorView === "instagram"'''
assert old_seg_counts in code, "old_seg_counts not found"
code = code.replace(old_seg_counts, new_seg_counts, 1)

# 5. Add 📸 INSTAGRAM badge in renderTable phone column when isIgOnly
old_phone_col = '''${{escapeHtml(d.phone || "Sem telefone")}}'''
new_phone_col = '''${{(!d.whatsapp_e164 || d.phone === "Via Instagram Direct" || d.outreach_channel === "Instagram Direct") ? '<span style="background:rgba(225,48,108,0.2);border:1px solid #e1306c;color:#f43f5e;padding:2px 6px;border-radius:3px;font-size:0.72rem;font-weight:800;">📸 INSTAGRAM</span>' : escapeHtml(d.phone || "Sem telefone")}}'''
assert old_phone_col in code, "old_phone_col not found"
code = code.replace(old_phone_col, new_phone_col, 1)

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Patched sales_ui.py with Instagram tab and badge successfully!")

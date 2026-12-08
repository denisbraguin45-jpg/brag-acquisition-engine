with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the end of applyFilters
af_idx = code.find('document.getElementById("filterCount").textContent = filtered.length;')
print(code[af_idx:af_idx+600])

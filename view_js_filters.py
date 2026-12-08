with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the applyFilters and render functions
apply_idx = code.find('function applyFilters()')
print("Code around applyFilters:")
print(code[apply_idx:apply_idx + 3500])

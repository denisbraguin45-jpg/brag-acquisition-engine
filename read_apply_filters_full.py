with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the end of applyFilters and how leads are rendered
af_idx = code.find('function applyFilters()')
print(code[af_idx:af_idx+1200])

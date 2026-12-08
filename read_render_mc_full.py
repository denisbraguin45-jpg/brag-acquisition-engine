with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the end of renderMobileCards
idx = code.find('function renderMobileCards(')
idx_end = code.find('function ', idx + 30)
print(code[idx:idx_end])

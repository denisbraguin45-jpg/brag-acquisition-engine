with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the main .leads-table-container block
idx = code.find('/* LEADS TABLE */')
print(code[idx:idx+800])

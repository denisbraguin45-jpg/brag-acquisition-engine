with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see renderTable
table_idx = code.find('function renderTable(')
print("Code around renderTable:")
print(code[table_idx:table_idx + 3500])

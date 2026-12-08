with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect CSS around .leads-table-container
idx = code.find('.leads-table-container {')
print(code[idx:idx+500])

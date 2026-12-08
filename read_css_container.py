with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect CSS to see how we can style Kanban and View Toggle
print("Searching for layout or table CSS:")
idx = code.find('.leads-table-container')
print(code[idx-200:idx+600])

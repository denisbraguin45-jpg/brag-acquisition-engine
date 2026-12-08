with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the main .leads-table-container CSS
idx = code.find('leads-table-container')
while idx != -1:
    print(code[max(0, idx-50):min(len(code), idx+150)])
    print('---')
    idx = code.find('leads-table-container', idx+21)

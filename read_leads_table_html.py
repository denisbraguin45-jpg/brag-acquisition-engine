with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the leads-table-container block in HTML again
idx = code.find('<div class="leads-table-container">')
print(code[idx:idx+1500])

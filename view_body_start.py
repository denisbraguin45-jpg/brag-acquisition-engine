with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# find body start
body_idx = code.find('<body')
print(code[body_idx:body_idx + 2500])

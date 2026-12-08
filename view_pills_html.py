with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

pill_idx = code.find('pillAll')
print("HTML around pillAll:")
print(code[pill_idx - 600:pill_idx + 1200])

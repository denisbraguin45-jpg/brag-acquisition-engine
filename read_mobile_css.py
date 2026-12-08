with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect CSS for mobile-view-tabs
idx = code.find('.mobile-view-tabs')
print(code[idx:idx+600])

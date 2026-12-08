with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect CSS around .badge-hot, .badge-warm, etc.
badge_idx = code.find('.badge-hot {')
print(code[badge_idx-100:badge_idx+600])

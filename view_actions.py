with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the actions below btnWaCallLead
btn_idx = code.find('id="btnWaCallLead"')
print("Code around action buttons:")
print(code[btn_idx:btn_idx + 3500])

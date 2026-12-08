with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the tabs and quick outcome pills
tabs_idx = code.find('class="partner-tabs"')
if tabs_idx != -1:
    print(code[tabs_idx:tabs_idx + 2500])
else:
    print("partner-tabs not found directly")

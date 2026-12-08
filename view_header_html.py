with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the header section: tabs for Bruce, Gabriel, General, Agenda, etc.
head_idx = code.find('<!-- 1. PARTNER TABS')
if head_idx != -1:
    print(code[head_idx:head_idx + 2500])
else:
    head_idx2 = code.find('class="header"')
    print(code[head_idx2:head_idx2 + 2500])

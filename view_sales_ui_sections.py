with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the header, stats cards, and table rendering
toolbar_idx = code.find('class="toolbar"')
print("Code around toolbar (2000 chars before, 2500 after):")
print(code[max(0, toolbar_idx - 1500):toolbar_idx + 2500])

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect line by line around toolbar
tb_start = code.find('<!-- 4. TOOLBAR FILTERS -->')
tb_end = code.find('<!-- 5. WORKSPACE: LEADS TABLE')
print(code[tb_start:tb_end])

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect CSS around .outcome-pills and .toolbar
tb_idx = code.find('.toolbar {')
print(code[tb_idx-200:tb_idx+800])

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the leads table container and mobile cards container in HTML
ws_start = code.find('<div class="sales-workspace">')
ws_end = code.find('</aside>', ws_start)
print(code[ws_start:ws_start+1200])
print("...")
print(code[ws_end:ws_end+500])

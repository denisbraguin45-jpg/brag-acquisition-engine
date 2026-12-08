with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the main .toolbar rule in CSS
import re
for m in re.finditer(r'^\s*\.toolbar\s*\{', code, re.MULTILINE):
    print(code[m.start():m.start()+400])
    print('---')

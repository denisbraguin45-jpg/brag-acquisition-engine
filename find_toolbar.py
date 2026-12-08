with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

import re
matches = list(re.finditer(r'class="toolbar"', code))
print(f"Toolbar matches: {len(matches)}")
for m in matches:
    print(code[m.start():m.start()+1200])
    print('='*50)

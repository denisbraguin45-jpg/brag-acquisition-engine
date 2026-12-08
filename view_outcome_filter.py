with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

import re
matches = list(re.finditer(r'currentOutcomeFilter', code))
print("currentOutcomeFilter matches:", len(matches))
for m in matches:
    print(code[max(0, m.start()-100):min(len(code), m.end()+200)])
    print('---')

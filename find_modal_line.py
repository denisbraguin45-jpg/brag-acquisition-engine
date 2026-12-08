with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if '</aside>' in l:
        print(f"aside ends at line: {i+1}")
    if 'id="logModal"' in l:
        print(f"logModal starts at line: {i+1}")

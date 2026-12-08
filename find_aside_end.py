with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see lines 1050 to 1100 to find where </aside> and workspace ends
lines = code.splitlines()
for i in range(1040, min(len(lines), 1120)):
    if '</aside>' in lines[i] or 'sales-workspace' in lines[i]:
        print(f"{i+1}: {lines[i]}")

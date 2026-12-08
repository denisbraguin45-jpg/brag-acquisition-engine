with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see lines 990 to 1040
lines = code.splitlines()
for i in range(990, min(len(lines), 1040)):
    print(f"{i+1}: {lines[i]}")

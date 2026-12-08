with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see lines 1010 to 1030
lines = code.splitlines()
for i in range(1010, min(len(lines), 1030)):
    print(f"{i+1}: {lines[i]}")

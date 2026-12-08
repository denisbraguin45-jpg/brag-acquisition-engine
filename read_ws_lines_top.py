with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see lines 980 to 1010
lines = code.splitlines()
for i in range(980, min(len(lines), 1010)):
    print(f"{i+1}: {lines[i]}")

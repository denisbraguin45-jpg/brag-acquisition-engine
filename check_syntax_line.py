with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect around line 2299
lines = code.splitlines()
for i in range(max(0, 2290), min(len(lines), 2320)):
    print(f"{i+1}: {lines[i]}")

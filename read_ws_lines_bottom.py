with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see lines 1210 to 1260 to see where workspace ends and scripts begin
lines = code.splitlines()
for i in range(1210, min(len(lines), 1260)):
    print(f"{i+1}: {lines[i]}")

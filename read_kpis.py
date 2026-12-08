with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Lines 860 to 920:")
for i in range(860, min(len(lines), 920)):
    print(f"{i+1}: {lines[i]}", end='')

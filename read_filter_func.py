with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Lines 1350 to 1420:")
for i in range(1350, min(len(lines), 1420)):
    print(f"{i+1}: {lines[i]}", end='')

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Lines 1150 to 1165:")
for i in range(1149, min(len(lines), 1165)):
    print(f"{i+1}: {lines[i]}", end='')

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Lines 945 to 1025:")
for i in range(945, min(len(lines), 1025)):
    print(f"{i+1}: {lines[i]}", end='')

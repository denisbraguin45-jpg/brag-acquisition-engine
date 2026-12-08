with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(755, 775):
    print(f"{i+1}: {lines[i]}", end='')

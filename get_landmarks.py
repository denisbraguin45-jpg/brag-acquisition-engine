with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
# Find key line landmarks
for i, line in enumerate(lines):
    if '<style>' in line:
        print(f"Style start: line {i+1}")
    elif '</style>' in line:
        print(f"Style end: line {i+1}")
    elif '<div class="sales-workspace">' in line:
        print(f"Sales workspace: line {i+1}")
    elif '<script>' in line:
        print(f"Script start: line {i+1}")
    elif '</script>' in line:
        print(f"Script end: line {i+1}")

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect CSS to see where to insert Kanban and View switch styles
style_end = code.find('</style>')
print("Style end found at:", style_end)
print(code[style_end-300:style_end])

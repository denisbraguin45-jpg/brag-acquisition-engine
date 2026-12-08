with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Find the start of kanban CSS and end of kanban CSS
start_css = code.find('/* === CRM VISUAL ORGANIZATION & KANBAN STYLES === */')
end_css = code.find('</style>', start_css)

css_part = code[start_css:end_css]
fixed_css = css_part.replace('{', '{{').replace('}', '}}')

code = code[:start_css] + fixed_css + code[end_css:]

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Escaped CSS braces successfully.")

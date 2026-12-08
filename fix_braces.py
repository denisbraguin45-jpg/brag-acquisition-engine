with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Find the start of the inserted javascript
start_js = code.find('let currentMainView = "table";')
end_js = code.find('function applyFilters()', start_js)

js_part = code[start_js:end_js]
# Double the single braces in js_part that are not already doubled
# Let's inspect js_part
fixed_js = js_part.replace('{', '{{').replace('}', '}}')

code = code[:start_js] + fixed_js + code[end_js:]

with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Escaped braces in inserted js.")

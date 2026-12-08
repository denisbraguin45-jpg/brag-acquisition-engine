with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect CSS styles, particularly table, toolbar, kpis, outcome pills
print("Total lines in sales_ui.py:", len(code.splitlines()))

# Let's see how scripts_json is formatted or where HTML template starts
html_start = code.find('HTML_TEMPLATE = """')
if html_start != -1:
    print("HTML_TEMPLATE starts at index:", html_start)
    print(code[html_start:html_start + 500])
else:
    print("Finding <!DOCTYPE html>")
    doc_idx = code.find('<!DOCTYPE html>')
    print("doc_idx:", doc_idx)
    print(code[max(0, doc_idx-200):doc_idx+300])

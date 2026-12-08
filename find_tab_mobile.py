with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see if tabMobileLeads is in the HTML
print("tabMobileLeads in HTML?", code.count("tabMobileLeads"))
idx = code.find("tabMobileLeads")
while idx != -1:
    print(code[max(0, idx-100):min(len(code), idx+150)])
    print('---')
    idx = code.find("tabMobileLeads", idx+15)

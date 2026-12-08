with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see HTML where mobileCardsContainer is located
idx = code.find('class="mobile-cards-container"')
if idx != -1:
    print(code[idx-200:idx+400])
else:
    print("mobile-cards-container class not found in HTML, checking id:")
    idx2 = code.find('mobileCardsContainer')
    print("Found at:", idx2)

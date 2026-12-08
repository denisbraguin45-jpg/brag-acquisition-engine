with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see what is right after <!-- LEADS TABLE -->
idx = code.find('mobileCardsContainer')
print(code[idx-200:idx+200])

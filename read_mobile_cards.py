with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect mobileCardsContainer HTML and renderMobileCards function
cards_idx = code.find('id="mobileCardsContainer"')
print("mobileCardsContainer HTML:")
print(code[cards_idx-100:cards_idx+300])

render_mc_idx = code.find('function renderMobileCards(')
print("\nrenderMobileCards JS:")
print(code[render_mc_idx:render_mc_idx+1500])

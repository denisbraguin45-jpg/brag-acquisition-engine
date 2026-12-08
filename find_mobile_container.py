with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see mobile cards container placement in the document
m_idx = code.find('mobileCardsContainer')
while m_idx != -1:
    print("Found mobileCardsContainer at:", m_idx)
    print(code[max(0, m_idx-100):min(len(code), m_idx+200)])
    print('---')
    m_idx = code.find('mobileCardsContainer', m_idx+20)

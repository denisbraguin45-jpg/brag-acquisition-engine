with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's see the assistant sidebar and notes/lead editing
asst_idx = code.find('class="assistant-sidebar"')
print("Assistant sidebar HTML:")
print(code[asst_idx:asst_idx + 3500])

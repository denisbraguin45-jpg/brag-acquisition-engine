with open('D:/app/brag-lead-hunter/backend/sales_ui.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect all segments in current sales_distribution_400.json
import json
with open('D:/app/brag-lead-hunter/demos/sales_distribution_400.json', 'r', encoding='utf-8') as f:
    sales = json.load(f)

segments = {}
for s in sales:
    seg = s.get('segment', 'Outros')
    segments[seg] = segments.get(seg, 0) + 1

print("Segments in sales distribution:")
for k, v in sorted(segments.items(), key=lambda x: -x[1]):
    print(f"  {k}: {v} leads")

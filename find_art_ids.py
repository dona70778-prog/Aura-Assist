import re

with open(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/Aura-Assist-catalogo-15.html', 'r', encoding='utf-8') as f:
    content = f.read()

defs_start = content.find('<defs>')
defs_end = content.find('</defs>')
defs_content = content[defs_start:defs_end]

# Find all id="art-" occurrences
for m in re.finditer(r'id="(art-[^"]+)"', defs_content):
    print(f'Found: {m.group(1)} at pos {m.start()}')
    ctx = defs_content[max(0,m.start()-50):m.start()+200]
    print(ctx[:300])
    print('---')
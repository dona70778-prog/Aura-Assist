import re

with open(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/Aura-Assist-catalogo-15.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find all SVG image definitions with base64
pattern = r'<image[^>]+href="data:image/(jpeg|png);base64,([A-Za-z0-9+/=]+)"'
matches = list(re.finditer(pattern, content))
print(f'Found {len(matches)} SVG image refs')

for i, m in enumerate(matches):
    pos = m.start()
    context = content[max(0,pos-200):pos+200]
    id_match = re.search(r'id="(art-[^"]+)"', context)
    art_id = id_match.group(1) if id_match else 'unknown'
    print(f'  Image {i}: art_id={art_id}, pos={pos}')
    # Also get the x,y,width,height
    xy_match = re.search(r'x="([^"]+)" y="([^"]+)" width="([^"]+)" height="([^"]+)"', context)
    if xy_match:
        print(f'    x={xy_match.group(1)} y={xy_match.group(2)} w={xy_match.group(3)} h={xy_match.group(4)}')
import re

svg_files = [
    'Aura-Assist-mappa-confronto.svg',
    'Aura-Assist-freddo-realistico.svg', 
    'Aura-Assist-acqua-realistico.svg',
    'Aura-Assist-MUZ-AP20VG.svg'
]

for svg_name in svg_files:
    path = f'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Tavole/Sorgenti/{svg_name}'
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    images = re.findall(r'<image[^>]*?href="data:image/(\w+);base64,([^"]+)"', text)
    print(f'{svg_name}: {len(images)} images')
    for i, (ext, b64) in enumerate(images):
        print(f'  [{i}] ext={ext}, len={len(b64)}')
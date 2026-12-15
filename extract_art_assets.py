import re
import base64
from pathlib import Path

# Read the catalog HTML
with open(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/Aura-Assist-catalogo-15.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Output directory
img_dir = Path(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/mappe-stile/img')
img_dir.mkdir(parents=True, exist_ok=True)

# Find the defs section
defs_start = content.find('<defs>')
defs_end = content.find('</defs>')
defs_content = content[defs_start:defs_end]

# Find all g elements with id="art-..." and their image children
# Pattern to find each art asset group
art_pattern = r'<g id="(art-[^"]+)">(.*?)</g>'
art_matches = list(re.finditer(art_pattern, defs_content, re.DOTALL))

print(f"Found {len(art_matches)} art assets")

for m in art_matches:
    art_id = m.group(1)
    art_content = m.group(2)
    
    # Find image in this art asset
    img_match = re.search(r'<image[^>]+href="data:image/(jpeg|png);base64,([A-Za-z0-9+/=]+)"', art_content)
    if img_match:
        img_type = img_match.group(1)
        b64_data = img_match.group(2)
        
        # Get x, y, width, height
        xy_match = re.search(r'x="([^"]+)" y="([^"]+)" width="([^"]+)" height="([^"]+)"', art_content)
        if xy_match:
            x, y, w, h = xy_match.groups()
            print(f"  {art_id}: type={img_type}, x={x}, y={y}, w={w}, h={h}, len={len(b64_data)}")
        else:
            print(f"  {art_id}: type={img_type}, len={len(b64_data)}")
        
        # Save
        try:
            img_data = base64.b64decode(b64_data)
            filename = f"{art_id}.jpg"
            filepath = img_dir / filename
            with open(filepath, 'wb') as f:
                f.write(img_data)
            print(f"    Saved: {filename} ({len(img_data)} bytes)")
        except Exception as e:
            print(f"    Error: {e}")
    else:
        print(f"  {art_id}: NO IMAGE FOUND")

# Also extract from Tavole/Sorgenti SVG files for maps that have them
print("\n--- Extracting from Tavole/Sorgenti ---")
import subprocess
result = subprocess.run([
    'python3', '-c',
    '''
import re, base64
from pathlib import Path

svg_files = {
    "freddo": "Aura-Assist-freddo-realistico.svg",
    "acqua": "Aura-Assist-acqua-realistico.svg",
    "confronto": "Aura-Assist-mappa-confronto.svg",
    "muz": "Aura-Assist-MUZ-AP20VG.svg"
}

out_dir = Path(r"C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/mappe-stile/img")
out_dir.mkdir(parents=True, exist_ok=True)

for name, svg_name in svg_files.items():
    path = Path(r"C:/Users/dona7/OneDrive/Desktop/Aura Assist/Tavole/Sorgenti") / svg_name
    text = path.read_text(encoding="utf-8")
    images = re.findall(r\'<image[^>]*?href="data:image/(\w+);base64,([^"]+)"\', text)
    print(f"{svg_name}: {len(images)} images")
    for i, (ext, b64) in enumerate(images):
        img_data = base64.b64decode(b64)
        filename = f"{name}-{i}.jpg"
        filepath = out_dir / filename
        filepath.write_bytes(img_data)
        print(f"  [{i}] Saved: {filename} ({len(img_data)} bytes)")
'''
], capture_output=True, text=True)
print(result.stdout)
if result.stderr:
    print(result.stderr)
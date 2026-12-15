import re
import base64
from pathlib import Path

with open(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/Aura-Assist-catalogo-15.html', 'r', encoding='utf-8') as f:
    content = f.read()

defs_start = content.find('<defs>')
defs_end = content.find('</defs>')
defs_content = content[defs_start:defs_end]

img_dir = Path(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/mappe-stile/img')
img_dir.mkdir(parents=True, exist_ok=True)

# Find all image elements with id="art-..."
pattern = r'<image id="(art-[^"]+)"[^>]+href="data:image/(png|jpeg);base64,([A-Za-z0-9+/=]+)"'
matches = list(re.finditer(pattern, defs_content))

print(f"Found {len(matches)} art assets")

for m in matches:
    art_id = m.group(1)
    img_type = m.group(2)
    b64_data = m.group(3)
    
    print(f"  {art_id}: type={img_type}, len={len(b64_data)}")
    
    try:
        img_data = base64.b64decode(b64_data)
        filename = f"{art_id}.jpg"
        filepath = img_dir / filename
        with open(filepath, 'wb') as f:
            f.write(img_data)
        print(f"    Saved: {filename} ({len(img_data)} bytes)")
    except Exception as e:
        print(f"    Error: {e}")

print("\nDone!")
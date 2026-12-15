import re
import base64
from pathlib import Path

# Read the catalog HTML
with open(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/Aura-Assist-catalogo-15.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Output directory
img_dir = Path(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/mappe-stile/img')
img_dir.mkdir(parents=True, exist_ok=True)

# Find all SVG image definitions with base64 in the defs section
# Pattern: <image ... href="data:image/...;base64,..." ... id="art-..." or within art- group
pattern = r'<image[^>]+href="data:image/(jpeg|png);base64,([A-Za-z0-9+/=]+)"[^>]*>'

# Find the defs section
defs_start = content.find('<defs>')
defs_end = content.find('</defs>')
if defs_start >= 0 and defs_end >= 0:
    defs_content = content[defs_start:defs_end]
    print(f"Defs section: {len(defs_content)} chars")
    
    matches = list(re.finditer(pattern, defs_content))
    print(f"Found {len(matches)} images in defs")
    
    for i, m in enumerate(matches):
        img_type = m.group(1)
        b64_data = m.group(2)
        pos = m.start()
        
        # Get context to find art- id
        context_start = max(0, pos - 300)
        context = defs_content[context_start:pos+100]
        
        # Find the parent group id (art-...)
        art_match = re.search(r'<g[^>]+id="(art-[^"]+)"', context)
        if not art_match:
            # Search backwards for g id
            broader_context = defs_content[max(0, pos-1000):pos+100]
            art_match = re.search(r'<g[^>]+id="(art-[^"]+)"', broader_context)
        
        art_id = art_match.group(1) if art_match else f"unknown-{i}"
        
        # Also get x, y, width, height
        xy_match = re.search(r'x="([^"]+)" y="([^"]+)" width="([^"]+)" height="([^"]+)"', context)
        if xy_match:
            x, y, w, h = xy_match.groups()
            print(f"  [{i}] art_id={art_id}, x={x}, y={y}, w={w}, h={h}, type={img_type}, len={len(b64_data)}")
        else:
            print(f"  [{i}] art_id={art_id}, type={img_type}, len={len(b64_data)}")
        
        # Save the image
        try:
            img_data = base64.b64decode(b64_data)
            filename = f"{art_id}-{i}.jpg"
            filepath = img_dir / filename
            with open(filepath, 'wb') as f:
                f.write(img_data)
            print(f"    Saved: {filename} ({len(img_data)} bytes)")
        except Exception as e:
            print(f"    Error: {e}")

# Also check for images directly in article bodies (for maps 01-03)
print("\n--- Checking article bodies for base64 images ---")
article_pattern = r'<article id="(tavola-[^"]+)"'
articles = list(re.finditer(article_pattern, content))
for i, (name, pos) in enumerate([(m.group(1), m.start()) for m in articles]):
    next_pos = articles[i+1].start() if i+1 < len(articles) else len(content)
    article_content = content[pos:next_pos]
    
    img_matches = list(re.finditer(r'href="data:image/(jpeg|png);base64,([A-Za-z0-9+/=]+)"', article_content))
    if img_matches:
        print(f"  {name}: {len(img_matches)} images in article body")
        for j, m in enumerate(img_matches):
            b64 = m.group(2)
            print(f"    [{j}] len={len(b64)}")
            # Save
            try:
                img_data = base64.b64decode(b64)
                filename = f"{name.replace('tavola-', '')}-article-{j}.jpg"
                filepath = img_dir / filename
                with open(filepath, 'wb') as f:
                    f.write(img_data)
                print(f"      Saved: {filename}")
            except Exception as e:
                print(f"      Error: {e}")

print("\nDone!")
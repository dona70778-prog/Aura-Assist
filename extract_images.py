import re
import base64
import os
from pathlib import Path

# Read the catalog HTML
with open(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/Aura-Assist-catalogo-15.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Output directory
img_dir = Path(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/mappe-stile/img')
img_dir.mkdir(parents=True, exist_ok=True)

# Find all base64 JPEG images in the HTML
# Pattern: data:image/jpeg;base64,<data> or data:image/png;base64,<data>
pattern = r'data:image/(jpeg|png);base64,([A-Za-z0-9+/=]+)'

matches = list(re.finditer(pattern, content))
print(f"Found {len(matches)} base64 images")

# Extract article boundaries to associate images with maps
article_starts = {}
for m in re.finditer(r'<article id="(tavola-[^"]+)"', content):
    article_starts[m.group(1)] = m.start()

article_list = sorted(article_starts.items(), key=lambda x: x[1])
print("Articles found:")
for name, pos in article_list:
    print(f"  {name} at position {pos}")

# Map article IDs to map numbers
article_to_map = {
    'tavola-caldo': '01',
    'tavola-freddo': '02',
    'tavola-acqua': '03',
    'tavola-avvio': '04',
    'tavola-05': '05',
    'tavola-06': '06',
    'tavola-07': '07',
    'tavola-08': '08',
    'tavola-09': '09',
    'tavola-10': '10',
    'tavola-11': '11',
    'tavola-12': '12',
    'tavola-13': '13',
    'tavola-14': '14',
    'tavola-15': '15',
}

# For each image, find which article it belongs to
for i, match in enumerate(matches):
    img_type = match.group(1)
    b64_data = match.group(2)
    pos = match.start()
    
    # Find containing article
    containing_article = None
    for name, start_pos in article_list:
        if start_pos <= pos:
            containing_article = name
        else:
            break
    
    if containing_article and containing_article in article_to_map:
        map_num = article_to_map[containing_article]
        
        # Determine image role from context (look at surrounding HTML)
        context_start = max(0, pos - 500)
        context = content[context_start:pos]
        
        # Try to determine image name from alt text or nearby text
        alt_match = re.search(r'aria-label="([^"]*)"', context)
        alt_text = alt_match.group(1) if alt_match else f"image-{i}"
        
        # Sanitize filename
        safe_name = re.sub(r'[^a-zA-Z0-9_-]', '-', alt_text.lower())[:50]
        filename = f"{map_num}-{safe_name}.jpg"
        
        # Decode and save
        try:
            img_data = base64.b64decode(b64_data)
            filepath = img_dir / filename
            with open(filepath, 'wb') as f:
                f.write(img_data)
            print(f"Saved: {filename} ({len(img_data)} bytes) for map {map_num}")
        except Exception as e:
            print(f"Error saving {filename}: {e}")
    else:
        print(f"Image {i} at pos {pos}: no containing article found")

print("\nDone!")
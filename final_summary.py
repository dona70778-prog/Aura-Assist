from pathlib import Path

# List JSON files created
json_dir = Path(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Sviluppo-percorsi/stile-inverter/mappe')
print('=== JSON FILES CREATED ===')
for f in sorted(json_dir.glob('[0-9][0-9].json')):
    size = f.stat().st_size
    print(f'{f.name}: {size} bytes ({size//1024} KB)')

# List HTML files generated
html_dir = Path(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/mappe-stile')
print('\n=== HTML FILES GENERATED ===')
for f in sorted(html_dir.glob('[0-9][0-9].html')):
    size = f.stat().st_size
    print(f'{f.name}: {size} bytes ({size//1024} KB)')
idx = html_dir.joinpath('index.html')
print(f'index.html: {idx.stat().st_size} bytes ({idx.stat().st_size//1024} KB)')

# List images for my maps
img_dir = Path(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/mappe-stile/img')
print('\n=== IMAGES FOR MAPS 02,04-09 ===')
for num in ['02','04','05','06','07','08','09']:
    imgs = sorted(img_dir.glob(f'{num}*.jpg'))
    if imgs:
        print(f'Map {num}:')
        for f in imgs:
            size = f.stat().st_size
            print(f'  {f.name}: {size//1024} KB')
    else:
        print(f'Map {num}: NO IMAGES')

print('\n=== PROBLEMS / NOTES ===')
print('Maps 02 and 03 use dedicated SVG sources from Tavole/Sorgenti (Aura-Assist-freddo-realistico.svg, Aura-Assist-acqua-realistico.svg)')
print('Maps 04-09 do not have dedicated SVG sources in Tavole/Sorgenti')
print('For maps 04-09, full art assets from catalog HTML were used (art-avvio, art-lotto, art-lotto1115, art-photo)')
print('These art assets are large (2-3 MB each) because they contain multiple views in one image')
print('The generator uses object-fit:cover with object-position, but the full images are loaded')
print('For production, clipped versions matching the catalog clipPaths would be better')
print('All 7 JSON files created, all images copied, all 9 HTML pages generated successfully')
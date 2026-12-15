import re

with open(r'C:/Users/dona7/OneDrive/Desktop/Aura Assist/Prototipo/Aura-Assist-catalogo-15.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find tavola-freddo article (map 02)
start = content.find('<article id="tavola-freddo"')
end = content.find('<article id="tavola-acqua"')
article_02 = content[start:end]
print("=== MAP 02 (tavola-freddo) ===")
print(article_02[:8000])

# Find tavola-avvio article (map 04)
start = content.find('<article id="tavola-avvio"')
end = content.find('<article id="tavola-05"')
article_04 = content[start:end]
print("\n=== MAP 04 (tavola-avvio) ===")
print(article_04[:8000])

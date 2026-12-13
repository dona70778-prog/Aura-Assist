"""Estrae le immagini base dai sorgenti SVG approvati e le salva separate.

Output: Prototipo/mappe-stile/img/  (JPEG, usati da genera_mappe.py)
Uso: python estrai_immagini.py
"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Tavole" / "Sorgenti"
OUT = ROOT / "Prototipo" / "mappe-stile" / "img"

# file di destinazione -> (sorgente svg, indice immagine)
MAP = {
    "01-spaccato.jpg": ("Aura-Assist-mappa-confronto.svg", 1),
    "01-batteria.jpg": ("Aura-Assist-mappa-confronto.svg", 2),
    "01-ventola.jpg": ("Aura-Assist-mappa-confronto.svg", 3),
    "03-spaccato.jpg": ("Aura-Assist-acqua-realistico.svg", 1),
    "03-goccia.jpg": ("Aura-Assist-acqua-realistico.svg", 2),
    "03-tubo.jpg": ("Aura-Assist-acqua-realistico.svg", 3),
}


def images(svg_path: Path):
    text = svg_path.read_text(encoding="utf-8")
    return re.findall(r'<image[^>]*?href="data:image/(\w+);base64,([^"]+)"', text)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cache = {}
    for name, (svg_name, index) in MAP.items():
        svg_path = SRC / svg_name
        if svg_name not in cache:
            cache[svg_name] = images(svg_path)
        found = cache[svg_name]
        ext, b64 = found[index]
        target = OUT / name
        target.write_bytes(base64.b64decode(b64))
        print(f"{name:22s} <- {svg_name}[{index}] {target.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()

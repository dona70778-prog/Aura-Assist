"""Ritaglia le immagini dei poster dai ritagli gia' approvati nel catalogo.

Il catalogo (Prototipo/Aura-Assist-catalogo-15.html) mostra ogni tavola con
<svg viewBox="x y w h"><use href="#art-XXX"/></svg>: ogni viewBox e' il ritaglio
approvato. Questo script prende quegli stessi ritagli dal PNG originale e li
salva separati, cosi' le pagine non caricano piu' l'asset intero.

Input:  Prototipo/Aura-Assist-catalogo-15.html + Sviluppo-percorsi/stile-inverter/mappe/*.json
Output: Prototipo/mappe-stile/img/NN-nome.jpg

Uso: python ritaglia_immagini.py
"""
import base64
import io
import json
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
CATALOGO = ROOT / "Prototipo" / "Aura-Assist-catalogo-15.html"
MAPPE = Path(__file__).resolve().parent / "mappe"
OUT = ROOT / "Prototipo" / "mappe-stile" / "img"

# cartella del catalogo -> numero della mappa.
# La mappa 02 usa anche l'immagine di apertura del catalogo come spaccato (EROE).
# 01 e 03 restano fuori: i loro spaccati vengono da Tavole/Sorgenti (estrai_immagini.py).
ARTICOLI = {
    "tavola-freddo": "02",
    "tavola-avvio": "04",
    "tavola-05": "05",
    "tavola-06": "06",
    "tavola-07": "07",
    "tavola-08": "08",
    "tavola-09": "09",
    "tavola-10": "10",
    "tavola-11": "11",
    "tavola-12": "12",
    "tavola-13": "13",
    "tavola-14": "14",
    "tavola-15": "15",
}
EROE = {"02": "tavola-freddo"}

QUALITA = 85
QUALITA_EROE = 88
LARGHEZZA_MAX = 1100


def decode_assets(testo: str) -> dict:
    """id immagine -> (PIL Image, larghezza dichiarata)."""
    assets = {}
    pattern = re.compile(
        r'<image id="(art-[^"]+)" width="(\d+)" height="(\d+)"[^>]*?href="data:image/\w+;base64,([^"]+)"'
    )
    for nome, larghezza, altezza, b64 in pattern.findall(testo):
        img = Image.open(io.BytesIO(base64.b64decode(b64)))
        assets[nome] = (img.convert("RGB"), int(larghezza))
    return assets


def corpo_articolo(testo: str, art_id: str) -> str:
    i = testo.find(f'id="{art_id}"')
    j = testo.find("<article", i + 1)
    return testo[i: j if j != -1 else len(testo)]


def ritagli(testo: str) -> dict:
    """numero mappa -> [ (art, (x, y, w, h)), ... ] nell'ordine del catalogo."""
    uscite = {}
    for art_id, numero in ARTICOLI.items():
        corpo = corpo_articolo(testo, art_id)
        coppie = re.findall(
            r'<svg class="[^"]*" viewBox="([\d.\s]+)"[^>]*>.*?href="#(art-[^"]+)"', corpo, re.S
        )
        if not coppie:
            print(f"!! nessun ritaglio per {art_id}")
            continue
        uscite[numero] = [(art, tuple(float(v) for v in vb.split())) for vb, art in coppie]
    return uscite


def eroe(testo: str, art_id: str):
    """Immagine di apertura dell'articolo: (immagine, viewBox) o None."""
    corpo = corpo_articolo(testo, art_id)
    trovato = re.search(
        r'<svg[^>]*viewBox="([\d.\s]+)"[^>]*>\s*<image href="data:image/\w+;base64,([^"]+)"', corpo
    )
    if not trovato:
        return None
    vb = tuple(float(v) for v in trovato.group(1).split())
    return Image.open(io.BytesIO(base64.b64decode(trovato.group(2)))).convert("RGB"), vb


def nomi_immagini(numero: str) -> list:
    """Nomi dei file usati dal JSON, nell'ordine: spaccato, verifiche."""
    dati = json.loads((MAPPE / f"{numero}.json").read_text(encoding="utf-8"))
    nomi = [dati["spaccato"]["img"]]
    for voce in dati["verifiche"]["voci"]:
        if voce.get("img"):
            nomi.append(voce["img"])
    return nomi


def salva(immagine, destinazione: Path, larghezza_max: int, qualita: int):
    if immagine.width > larghezza_max:
        rapporto = larghezza_max / immagine.width
        immagine = immagine.resize(
            (larghezza_max, round(immagine.height * rapporto)), Image.LANCZOS
        )
    vecchio = destinazione.stat().st_size // 1024 if destinazione.exists() else 0
    immagine.save(destinazione, "JPEG", quality=qualita, optimize=True, progressive=True)
    nuovo = destinazione.stat().st_size // 1024
    return immagine.size, vecchio, nuovo


def main():
    testo = CATALOGO.read_text(encoding="utf-8")
    assets = decode_assets(testo)
    mappa_ritagli = ritagli(testo)
    OUT.mkdir(parents=True, exist_ok=True)

    for numero, elenco in sorted(mappa_ritagli.items()):
        nomi = nomi_immagini(numero)
        if len(nomi) > len(elenco):
            print(f"!! {numero}: {len(nomi)} immagini richieste, {len(elenco)} ritagli disponibili")
            continue
        if numero in EROE:
            trovato = eroe(testo, EROE[numero])
            if trovato is None:
                print(f"!! {numero}: immagine di apertura non trovata")
                continue
            immagine, _ = trovato
            dimensione, vecchio, nuovo = salva(
                immagine, OUT / Path(nomi[0]).name, 1200, QUALITA_EROE
            )
            print(f"{numero} {Path(nomi[0]).name:22s} {'apertura':12s} "
                  f"{dimensione[0]}x{dimensione[1]}  {vecchio:5d} -> {nuovo:4d} KB")
            nomi = nomi[1:]
        for nome, (art, (x, y, larghezza, altezza)) in zip(nomi, elenco):
            img, dichiarata = assets[art]
            scala = img.width / dichiarata
            riquadro = (
                round(x * scala),
                round(y * scala),
                round((x + larghezza) * scala),
                round((y + altezza) * scala),
            )
            dimensione, vecchio, nuovo = salva(
                img.crop(riquadro), OUT / Path(nome).name, LARGHEZZA_MAX, QUALITA
            )
            print(f"{numero} {Path(nome).name:22s} {art:12s} "
                  f"{dimensione[0]}x{dimensione[1]}  {vecchio:5d} -> {nuovo:4d} KB")


if __name__ == "__main__":
    main()

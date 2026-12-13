"""Aggiorna solo le immagini nel prototipo mobile. Non altera diagnosi o script."""
from pathlib import Path
from base64 import b64encode
from html import escape
import re
import struct

local = Path(__file__).resolve().parent
def find(name):
    for base in (local, local.parent, local.parent/'Prototipo'):
        p = base/name
        if p.is_file(): return p
    raise FileNotFoundError(name)

original = find('Aura-Assist-percorsi-taste.html').read_text(encoding='utf-8')
photos = find('Aura-Assist-dettagli-fotorealistici.png').read_bytes()
assert photos.startswith(b'\x89PNG\r\n\x1a\n')
w,h = struct.unpack('>II',photos[16:24])
assert w%2==0 and h%4==0
cell_w,cell_h = w//2,h//4
b64 = b64encode(photos).decode('ascii')

# Configurazione in pixel locali alla griglia 1024 × 1536.
# Il punto serve a orientarsi, non indica dove misurare per un modello specifico.
plans = {
 'caldo': {1: (0,'Ventola dietro la griglia di protezione',(260, 200)),
           2: (1,'Display di un comando a parete, senza codice di esempio',(776, 132))},
 'freddo': {
   0: (2,'Unità interna: osserva il flusso all’uscita inferiore',(300, 665)),
   1: (3,'Griglia superiore di ripresa: qui entra l’aria',(747, 566)),
   2: (4,'Bocchetta inferiore di mandata: da qui esce l’aria',(270, 954))},
 'acqua': {
   0: (5,'Goccia sul bordo inferiore dell’unità interna',(770, 1034)),
   1: (6,'Tratto visibile del tubo di scarico fissato alla parete',(243, 1371)),
   2: (7,'Estremità libera del tubo di scarico, separata dal suolo',(785, 1364))}
}

def mount(m):
    key, plate = m.groups()
    for step,(tile,alt,focus) in plans[key].items():
        col,row=tile%2,tile//2
        x,y=col*cell_w,row*cell_h
        # Margine interno di 8 px per non mostrare il confine fra le foto.
        box=f'{x+8} {y+8} {cell_w-16} {cell_h-16}'
        img=f'<svg class="close-up" viewBox="{box}" role="img" aria-label="{escape(alt)}"><defs><clipPath id="crop-{tile}"><rect x="{x+8}" y="{y+8}" width="{cell_w-16}" height="{cell_h-16}"/></clipPath></defs><use clip-path="url(#crop-{tile})" href="#art-photo"/>'
        if focus is not None:
            fx,fy=(round(focus[0]*w/1024),round(focus[1]*h/1536))
            img+=f'<circle cx="{fx}" cy="{fy}" r="16" fill="none" stroke="#142739" stroke-width="8"/><circle cx="{fx}" cy="{fy}" r="16" fill="none" stroke="#ffdc70" stroke-width="5"/>'
        img+='</svg>'
        match=rf'(<figure class="primo-piano" data-visual="{step}"[^>]*>)<svg.*?</svg>'
        plate,n=re.subn(match,lambda s:s[1]+img,plate,count=1)
        assert n==1, (key,step)
    plate=re.sub(r'(<figure class="primo-piano"[^>]*>.*?<figcaption>.*?)(</figcaption>)',r'\1<span class="didascalia-nota">Illustrazione fotorealistica, non di un modello specifico.</span>\2',plate,flags=re.S)
    return f'<article id="tavola-{key}"'+plate

doc,n=re.subn(r'<article id="tavola-(caldo|freddo|acqua)"(.*?</article>)',mount,original,flags=re.S)
assert n==3 and doc.count('href="#art-photo"')==8
doc=doc.replace('</defs></svg>',f'<image id="art-photo" width="{w}" height="{h}" href="data:image/png;base64,{b64}"/></defs></svg>',1)
for key in ('freddo','acqua'):
    # I tre PNG delle vecchie tavole restano nei sorgenti, ma non caricarli se non usati.
    assert f'href="#art-{key}"' not in doc
    doc=re.sub(rf'<image id="art-{key}" [^>]*/>','',doc,count=1)
doc=doc.replace('</style>', '''
.step-visuals .primo-piano {background:#fff}
.step-visuals .close-up {max-height:300px;border-radius:.42rem;background:#edf5fb}
.step-visuals .didascalia-nota {
 display:block;
 color:#566c82;font-size:.81rem;margin-top:.25rem
}
</style>''',1)
scripts=lambda val:re.findall(r'<script>(.*?)</script>',val,flags=re.S)
assert scripts(original)==scripts(doc)
output=local/'Aura-Assist-percorsi-fotorealistici.html'
output.write_text(doc,encoding='utf-8')
print(output.name,output.stat().st_size)

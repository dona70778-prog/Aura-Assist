"""Ricostruisce il prototipo mobile autonomo dalle tavole originali di Aura Assist."""
from pathlib import Path
from base64 import b64encode
import re
from html import escape

root = Path(__file__).resolve().parent
def source(name):
    for folder in (root, root.parent / 'Prototipo', root.parent / 'Tavole'):
        p = folder / name
        if p.is_file(): return p
    raise FileNotFoundError(name)

doc = source('Aura-Assist-tavole-realistiche.html').read_text(encoding='utf-8')
doc = doc.replace('Aura Assist · 3 tavole tecniche','Aura Assist · Diagnosi visive')
doc = doc.replace('3 tavole tecniche</span>', 'Diagnosi visive</span>')
doc = doc.replace('<main>', '<main><noscript><p class="warn">Attiva JavaScript per aprire i percorsi a tappe.</p></noscript>',1)
def embed(png):
    return 'data:image/png;base64,'+ b64encode(source(png).read_bytes()).decode('ascii')

defs = '<svg aria-hidden="true" width="0" height="0" style="position:absolute"><defs>'
for key, name, height in [('caldo','mappa-confronto',1825),('freddo','freddo-realistico',1360),('acqua','acqua-realistico',1360)]:
    defs += f'<image id="art-{key}" width="1000" height="{height}" preserveAspectRatio="none" href="{embed("Aura-Assist-"+name+".png")}"/>'
defs += '</defs></svg>'
doc = doc.replace('<main>', '<main>'+defs,1)

specs = {
 'caldo': (('A · Batteria','B · Ventilatore','C · Scheda'),('Spazio aria','Ventola','Codice o spia'),
   [('Passaggio dell’aria','Vista dall’alto: mandata libera e possibile ritorno verso la ripresa. Schema concettuale, non in scala.','35 805 930 196'),
    ('Ventilatore','Distingui il calo del flusso dall’arresto dell’unità.','355 1140 266 128'),
    ('Codice o spia','Cerca il segnale sul comando o sul display accessibile.','670 1140 279 128')]),
 'freddo': (('A · Flusso','B · Ripresa','C · Mandata'),('Flusso','Ripresa','Mandata'),
   [('Flusso d’aria','Osserva la mandata e confronta il flusso alla stessa velocità.','44 741 279 128'),
    ('Temperatura in ripresa','La ripresa è l’aria in ingresso, non la superficie della griglia.','358 741 279 128'),
    ('Temperatura in mandata','Abbina la temperatura in uscita alla ripresa della stessa prova.','672 741 279 128')]),
 'acqua': (('A · Split','B · Tubo','C · Terminale'),('Perdita','Tubo','Terminale'),
   [('Punto della perdita','Distingui acqua sotto lo split, a parete o solo allo scarico esterno.','44 741 279 128'),
    ('Percorso del tubo','Osserva solo il tratto visibile e confrontalo con lo schema del modello.','358 741 279 128'),
    ('Terminale di scarico','Da fuori, osserva se l’estremità è libera o immersa.','672 741 279 128')])
}
def refine(m):
    key, plate = m.groups()
    parts, names, shots = specs[key]
    number = list(specs).index(key)+1
    plate = re.sub(r'(<p class="kicker">)([^<]+)',rf'\g<1>Diagnosi {number:02} / \2',plate,count=1)
    hero, content = plate.split('<section class="panel content"',1)
    hero = re.sub(r'<text ([^>]+)>([123])</text>',lambda t: f'<text {t[1]}>{"ABC"[int(t[2])-1]}</text>',hero)
    hero = re.sub(r'(<svg class="diagram"[^>]+aria-label=")[^"]+',r'\1Spaccato indicativo con tre richiami identificati dalle lettere A, B e C',hero,count=1)
    hero, nav = hero.split('<div class="legend"',1)
    pieces = '<ul class="part-list" aria-label="Legenda dello spaccato">' + ''.join('<li>'+escape(p)+'</li>' for p in parts)+'</ul>'
    nav = '<div class="legend"'+nav
    nav = re.sub(r'(>)[123] · [^<]+',lambda n: '>'+n[0][1]+' · '+names[int(n[0][1])-1],nav)
    assert nav.rstrip().endswith('</section>')
    nav = nav[:nav.rindex('</section>')]
    hero += pieces+'</section>\n'
    content = '<section class="panel content"'+content
    figs = '<div class="step-visuals">'
    for i,(title, caption, area) in enumerate(shots):
        tag = 'vista-confronto' if key=='caldo' and i==0 else 'primo-piano'
        figs += f'<figure class="{tag}" data-visual="{i}"'+(' hidden' if i else '')+f'><svg viewBox="{area}" role="img" aria-label="{escape(title)}"><use href="#art-{key}"/></svg><figcaption>{escape(caption)}</figcaption></figure>'
    figs += '</div>'
    content = re.sub(r'(<h2[^>]*></h2>)',r'\1'+figs,content,count=1)
    content = content.replace('<p id="step" class="kicker"></p>',nav+'<p id="step" class="kicker"></p>').replace('<p class="kicker" data-out="step"></p>',nav+'<p class="kicker" data-out="step"></p>')
    if key=='caldo':
        content=content.replace('<div class="toolbar"><button id="reset" type="button">Ricomincia dalla prima verifica</button></div>','<div class="toolbar"><button type="button" data-prev>Indietro</button><button id="reset" type="button">Ricomincia</button></div>')
    else:
        content=content.replace('</section></div>','<div class="toolbar"><button type="button" data-prev>Indietro</button><button type="button" data-reset>Ricomincia</button></div></section></div>',1)
    return f'<article id="tavola-{key}"'+hero+content
doc,n=re.subn(r'<article id="tavola-(caldo|freddo|acqua)"(.*?</article>)',refine,doc,flags=re.S)
assert n==3
doc=doc.replace('let index=0, nextIndex=null;',"""function showVisual(panel,i){
 panel.querySelectorAll('[data-visual]').forEach((el,j)=>{el.hidden=i!==j;});
 panel.querySelector('[data-prev]').disabled=i===0;
}
const hot=g('tavola-caldo');
hot.querySelector('[data-prev]').onclick=()=>{if(index>0)show(index-1,true);};
let index=0, nextIndex=null;""")
doc=doc.replace('index=i;const v=steps[i];','index=i;showVisual(hot,i);const v=steps[i];')
doc=doc.replace('let to=null;',"""let to=null, current=0;
 panel.querySelector('[data-prev]').onclick=()=>{if(current>0)show(current-1);};
 panel.querySelector('[data-reset]').onclick=()=>show(0);""")
doc=doc.replace('const [q,c,w,answers]=steps[i];','current=i;showVisual(panel,i);const [q,c,w,answers]=steps[i];')
doc=doc.replace("Salva il dato come osservazione","Tratta il dato come osservazione")
doc=doc.replace('</style>', '''
/* Direzione approvata: una verifica visiva per volta. */
:root{--ink:#112b49;--nav:#102b4b;--blue:#12678c;--line:#c8dce9;--pale:#f1f7fc}
body{background:radial-gradient(ellipse at 75% 4%,#e0eff9 0,transparent 58%),#f1f7fc;font-family:system-ui,sans-serif}
header{padding:.75rem max(1rem,calc((100vw - 1060px)/2));text-transform:uppercase;letter-spacing:.055em;font-size:1.04rem}header img{object-fit:cover}header span{font-size:.71rem}
main{width:min(1060px,calc(100% - 2*clamp(.65rem,3vw,1.3rem)));margin:.85rem auto 2rem}
.plate-nav{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.35rem}
.plate-nav button{background:#fff;text-align:center;padding:.5rem .3rem;font-size:clamp(.76rem,2.1vw,.94rem);line-height:1.15}
.plate-nav button[aria-pressed=true]{background:var(--nav)}
.intro{padding:.85rem 0 1rem}.kicker{text-transform:uppercase;color:#12678c;font-size:.81rem;letter-spacing:.105em}
h1{font-size:clamp(2.07rem,7.8vw,4.35rem);letter-spacing:-.058em;line-height:1;margin:.25rem 0 .65rem;max-width:17ch}
.intro p:last-child{padding-left:.65rem;border-left:3px solid #78b6d2}
.board{gap:1rem;grid-template-columns:minmax(0,.92fr) minmax(0,1fr)}
.panel{box-shadow:0 7px 25px rgba(16,43,75,.055);border-radius:1rem}
.drawing{color:var(--ink);background:linear-gradient(150deg,#eff8ff,#dbeaf6);padding:.8rem}
.drawing .kicker{color:#1e607e}.diagram{width:100%;height:auto;max-height:none;display:block;margin:.35rem 0 .15rem}
.pin path{stroke:#aa6c0d;stroke-width:2.4}.pin circle{fill:#fff0bf;stroke:#946012;stroke-width:1.5}.pin.active circle{fill:#ffce5c;stroke:#793e0c;stroke-width:2.6}
.part-list{display:flex;flex-wrap:wrap;gap:.32rem;margin:.5rem 0 0;padding:0;list-style:none}.part-list li{font-size:.8rem;background:#ffe8a6;color:#513507;font-weight:760;border-radius:.38rem;padding:.24rem .46rem}
.content{padding:clamp(.8rem,2.8vw,1.25rem);min-width:0}.content h2{font-size:clamp(1.45rem,4.6vw,2.05rem);line-height:1.13}
.legend{margin:0 0 .75rem;gap:.28rem}.legend button{background:#eef6fc;color:#153b59;border-color:#c4dcea;font-size:.79rem;line-height:1.15}
.legend button[aria-pressed=true]{background:#12678c;color:#fff;border-color:#12678c}.legend button:hover{border-color:#12678c}
.step-visuals figure{margin:.65rem 0 .75rem;padding:.3rem;border:1px solid #d5e5f1;border-radius:.7rem;background:#edf6fb}
.step-visuals svg{width:100%;height:auto;display:block;max-height:225px}.step-visuals figcaption{font-size:.875rem;line-height:1.35;color:#31546d;padding:.16rem .38rem .35rem}
.answers button{position:relative;background:#f4faff;padding-right:2rem;width:100%;line-height:1.3}.answers button::after{content:"›";position:absolute;right:.7rem;top:50%;transform:translateY(-50%);font-size:1.35rem;color:#12678c}.answers button:hover,.answers button[aria-pressed=true]{background:#dbf0fc}
.next button{background:var(--nav);color:#fff;border-color:var(--nav);width:100%;text-align:center}.next button:hover{background:#1b4668}
button:disabled{opacity:.55;cursor:default}
@media(max-width:720px){.board{grid-template-columns:1fr}.diagram{max-height:none}.intro{padding:.55rem 0 .75rem}.warn{margin:.75rem 0}}
@media(max-width:350px){header span{display:none}.legend button{font-size:.72rem}.measure-grid{grid-template-columns:1fr}}
</style>''',1)
assert doc.count('data-visual=')==9
(root/'Aura-Assist-percorsi-taste.html').write_text(doc,encoding='utf-8')

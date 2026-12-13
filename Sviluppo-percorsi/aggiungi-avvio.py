"""Aggiunge una quarta diagnosi alla versione fotorealistica senza alterare le altre."""
from pathlib import Path
import base64, json, struct
from html import escape
import argparse
p=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('base',type=Path)
parser.add_argument('--out',type=Path,default=p/'Aura-Assist-04-mancato-avvio.html')
args=parser.parse_args()
s=args.base.read_text(encoding='utf-8')
assert 'id="art-photo"' in s and 'tavola-avvio' not in s
image=(p/'Aura-Assist-04-dettagli-avvio.png').read_bytes()
assert image.startswith(b'\x89PNG\r\n\x1a\n')
w,h=struct.unpack('>II',image[16:24])
cw,ch=w//2,h//2
img=f'<image id="art-avvio" width="{w}" height="{h}" href="data:image/png;base64,{base64.b64encode(image).decode()}"/>'
s=s.replace('</defs></svg>',img+'</defs></svg>',1)
def picture(tile,alt,points):
 x,y=(tile%2)*cw,(tile//2)*ch
 clip=f'clip-avvio-{tile}'
 return (f'<svg class="close-up" viewBox="{x+10} {y+10} {cw-20} {ch-20}" role="img" aria-label="{escape(alt)}">'
         f'<defs><clipPath id="{clip}"><rect x="{x+10}" y="{y+10}" width="{cw-20}" height="{ch-20}"/></clipPath></defs>'
         f'<use href="#art-avvio" clip-path="url(#{clip})"/>{points}</svg>')
nav=[('Comando','Telecomando: cerca modalità e simbolo del timer','Cerca sul comando i simboli di modalità e timer. Il display da solo non prova che lo split abbia ricevuto il comando.'),
     ('Attesa','Unità esterna con griglia integra','Osserva l’unità esterna a distanza. Confronta il tempo trascorso con quello previsto per il modello.'),
     ('Spia','Spia di stato sullo split','Annota quale spia lampeggia, la sequenza e l’eventuale codice. La posizione della spia può cambiare.')]
photo_points=[(1203,120),(314,743),(1211,805)] # coordinate rispetto a un atlante 1536 × 1024
def mark(point):
 x,y=round(point[0]*w/1536),round(point[1]*h/1024)
 return f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#142739" stroke-width="8"/><circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#ffdc70" stroke-width="5"/>'
buttons=''.join(f'<button data-point="{i}" type="button">{i+1} · {lab}</button>' for i,(lab,_,_) in enumerate(nav))
figs=''.join(f'<figure class="primo-piano" data-visual="{i}"'+(' hidden' if i else '')+f'>{picture(i+1,alt,mark(photo_points[i]))}<figcaption>{cap}<span class="didascalia-nota">Illustrazione fotorealistica, non di un modello specifico.</span></figcaption></figure>' for i,(_,alt,cap) in enumerate(nav))
hero=picture(0,'Esempio di unità interna con mantello chiuso', '')
section=f'''<article id="tavola-avvio" class="plate" hidden>
<section class="intro"><p class="kicker">Diagnosi 04 / Avvio · Split inverter</p><h1 tabindex="-1">Si accende ma non parte</h1><p>Una spia o il display si accendono, ma il ciclo non parte. Prima distingui una richiesta assente, un’attesa prevista e una segnalazione di anomalia.</p></section>
<div class="board"><section class="panel drawing" aria-label="Punti di osservazione senza smontare">
<p class="kicker">Dove guardare</p>{hero}
<p style="font-size:.87rem;margin:.5rem 0">Unità interna generica, con mantello chiuso. L’avvio effettivo si valuta sulla sequenza descritta dal manuale, non sulla sola spia.</p>
<ul class="part-list"><li>Comando</li><li>Unità esterna</li><li>Spia dello split</li></ul></section>
<section class="panel content" aria-label="Verifiche di avvio">
<div class="legend">{buttons}</div>
<p class="kicker" data-out="step"></p><h2 tabindex="-1" data-out="question"></h2>
<div class="step-visuals">{figs}</div>
<p data-out="check"></p><p class="muted" data-out="why"></p><div class="answers" data-out="options"></div>
<div class="next" data-result hidden aria-live="polite"><p class="kicker">Prossima mossa</p><h3 data-out="resultTitle"></h3><p data-out="resultBody"></p><button data-next type="button">Vai alla verifica successiva</button></div>
<div class="toolbar"><button type="button" data-prev>Indietro</button><button type="button" data-reset>Ricomincia</button></div></section></div>
<p class="warn"><strong>Prima del ricambio:</strong> spia accesa e ventola esterna ferma non provano un guasto a scheda, ventola o compressore. Non aprire i pannelli né insistere con i riavvii. Se scatta una protezione elettrica o c’è odore di bruciato, interrompi l’uso e non riprovare.</p>
<details class="details"><summary>Mini-tabella e manuali di riferimento</summary>
<dl><dt><strong>Il comando non chiede ancora avvio</strong></dt><dd>Controlla timer, modalità e temperatura richiesta.</dd>
<dt><strong>Si avvia dopo il riavvio</strong></dt><dd>Confronta l’attesa con il modello; non usare un tempo universale.</dd>
<dt><strong>Resta fermo o segnala un’anomalia</strong></dt><dd>Registra sequenza, modello e condizioni prima di passare alla procedura di servizio.</dd></dl>
<p><a href="https://climatizzazione.mitsubishielectric.it/sites/default/files/documents/import/ib_msz-ap_2234.pdf#page=100">Mitsubishi Electric MSZ-AP · In caso di problemi, timer e riavvio</a>. <a href="https://www.daikin.eu/content/dam/document-library/user%20reference%20guide/ac/Split/CTXM-R%2CFTXM-R_4PEN518786-5F_User%20reference%20guide_English.pdf#page=51">Daikin CTXM-R/FTXM-R · Ricerca guasti, attesa dopo arresto o cambio modalità</a>. Sono esempi per quei modelli, non valori generali.</p>
</details></article>
'''
assert s.count('</main><script>')==1
s=s.replace('</main><script>',section+'</main><script>',1)
s=s.replace('</nav><article id="tavola-caldo"', '<button type="button" data-plate-nav="tavola-avvio">Si accende ma non parte</button></nav><article id="tavola-caldo"',1)
data=[
 ['Il comando sta chiedendo di partire?',
  'Controlla modalità, temperatura impostata rispetto a quella ambiente e timer di accensione. Osserva se lo split dà il riscontro previsto dal suo manuale, ad esempio un segnale acustico o una spia.',
  'Il display acceso sul comando non conferma che lo split abbia ricevuto la richiesta.',
  [['Timer attivo o temperatura già raggiunta','Prima chiarisci la richiesta','Il ciclo potrebbe non essere richiesto. Confronta le impostazioni con il manuale prima di interpretare l’attesa come guasto.',None],
   ['La richiesta è presente, ma il ciclo non parte','Verifica quanto tempo è trascorso','Se l’unità ha dato il riscontro previsto, annota l’ora del comando e passa all’attesa.',1],
   ['Non so se lo split risponde','Distingui comando e unità','Non dare per certo che il comando sia arrivato solo perché il suo schermo è acceso. Controlla se lo split o il suo comando mostrano un segnale riconoscibile.',2]]],
 ['Lo split è ancora nel tempo di attesa?',
  'Se è stato appena fermato o ha cambiato modalità, confronta il tempo trascorso con il manuale del tuo modello. Osserva da fuori e non premere ripetutamente il tasto di avvio.',
  'I tempi indicati per un altro modello non fanno testo. Un avvio tardivo in una singola occasione non spiega eventuali blocchi ricorrenti.',
  [['Riparte entro l’attesa prevista','Sequenza compatibile con l’attesa del modello','Annota dopo quanto è partito e verifica se il comportamento si ripete fuori dalle condizioni previste. Non emerge un componente da sostituire.',None],
   ['È ancora fermo oltre l’attesa prevista','Cerca una segnalazione','Registra richiesta, orario e comportamento delle due unità, poi controlla spia e display senza riavviare.',2],
   ['Non ho il tempo previsto','Non indovinare una soglia','Cerca la documentazione della variante esatta. Intanto puoi registrare se è presente un codice o una spia anomala.',2]]],
 ['C’è un codice o una spia che lampeggia?',
  'Prima di qualsiasi riavvio, annota modello, codice esatto o sequenza delle spie, modalità e cosa fanno unità interna ed esterna.',
  'Spia fissa, lampeggio e codice non hanno significato universale; contano il modello e lo stato in cui appaiono.',
  [['Vedo un codice o un lampeggio','Apri la procedura della variante esatta','Usa il segnale così come appare e confrontalo con il manuale. Un codice non identifica automaticamente il pezzo da sostituire.',None],
   ['Nessun segnale, richiesta presente e resta fermo','Documenta un mancato avvio persistente','Registra quali riscontri hai già visto, tempo trascorso e stato delle unità. Passa alla procedura di servizio del modello senza forzare l’avvio.',None],
   ['È scattata una protezione o c’è odore di bruciato','Non riprovare','Interrompi l’uso. Non riarmare ripetutamente la protezione e non aprire pannelli per cercare il guasto.',None]]]
]
assert s.count('const data={')==1
s=s.replace('const data={','const data={\n "tavola-avvio":'+json.dumps(data,ensure_ascii=False)+',',1)
s=s.replace('</style>','''.plate-nav{grid-template-columns:repeat(4,minmax(0,1fr))}
.drawing .close-up{width:100%;height:auto;display:block;margin:.42rem 0;border-radius:.5rem}
@media(max-width:600px){.plate-nav{grid-template-columns:repeat(2,minmax(0,1fr))}}
#tavola-avvio .details dd{margin:.18rem 0 .45rem}
</style>''',1)
assert s.count('data-plate-nav="tavola-avvio"')==1 and s.count('data-visual=')==12
args.out.write_text(s,encoding='utf-8')
print(args.out)

"""Estende il catalogo 04 con i lotti in catalogo_lotto.py. Non altera gli esiti esistenti."""
from pathlib import Path
import base64, json, struct, re, sys
from html import escape as e
from catalogo_lotto import CASES
p=Path(__file__).resolve().parent
s=Path(sys.argv[1]).read_text(encoding='utf-8')
def dim(raw):
 assert raw[:8]==b'\x89PNG\r\n\x1a\n'; return struct.unpack('>II',raw[16:24])
existing={}
for id in ['art-avvio','art-photo']:
 tag=re.search(fr'<image id="{id}" width="(\d+)" height="(\d+)"',s)
 assert tag is not None
 existing[id]=tuple(map(int,tag.groups()))
raw=(p/'Aura-Assist-05-10-dettagli.png').read_bytes()
w,h=dim(raw)
s=s.replace('</defs></svg>',f'<image id="art-lotto" width="{w}" height="{h}" href="data:image/png;base64,{base64.b64encode(raw).decode()}"/></defs></svg>',1)
slots={
 'brina':('art-lotto',3,2,0), 'vapore':('art-lotto',3,2,1),'acqua':('art-lotto',3,2,2),
 'base':('art-lotto',3,2,3),'filtro':('art-lotto',3,2,4),'batterie':('art-lotto',3,2,5),
 'fan':('art-photo',2,4,0),'ripresa':('art-photo',2,4,3),'mandata':('art-photo',2,4,4),
 'scarico':('art-photo',2,4,7),'comando':('art-avvio',2,2,1),'led':('art-avvio',2,2,3),
 'esterno':('art-avvio',2,2,2),'interno':('art-avvio',2,2,0)}
def pic(id,key,label):
 aid,cols,rows,n=slots[key]
 pw,ph=(w,h) if aid=='art-lotto' else existing[aid]
 cw,ch=pw//cols,ph//rows
 margin=16
 x,y=(n%cols)*cw+margin,(n//cols)*ch+margin
 sw,sh=cw-margin*2,ch-margin*2
 # Impedisce di mostrare le celle adiacenti nelle bande laterali.
 return f'<svg class="close-up" viewBox="{x} {y} {sw} {sh}" role="img" aria-label="{e(label)}"><defs><clipPath id="loc-{id}"><rect x="{x}" y="{y}" width="{sw}" height="{sh}"/></clipPath></defs><use clip-path="url(#loc-{id})" href="#{aid}"/></svg>'
heroes=['esterno','esterno','esterno','esterno','interno','interno']
catalog=[]
articles=[]
tabs=[]
done=len(re.findall(r'<article id="tavola-',s))
assert done==4
for n,(title,group,clue,warning,refs,steps) in enumerate(CASES,done+1):
 id=f'tavola-{n:02}'
 assert len(steps)==3 and refs and len({step[1] for step in steps})==3
 assert all(next is None or j<next<3 for j,step in enumerate(steps) for _,_,_,next in step[-1])
 tabs.append(f'<button type="button" class="catalog-card" data-plate-nav="{id}" data-category="{e(group)}">{e(title)}</button>')
 catalog.append((id,[list(step[3:]) for step in steps]))
 nav=''.join(f'<button data-point="{j}" type="button">{j+1} · {e(step[0])}</button>' for j,step in enumerate(steps))
 figures=''.join(f'<figure class="primo-piano" data-visual="{j}"'+(' hidden' if j else '')+'>'+pic(f'{n}-{j}',step[1],step[2])+f'<figcaption>{e(step[2])}<span class="didascalia-nota">Illustrazione fotorealistica, non di un modello specifico.</span></figcaption></figure>' for j,step in enumerate(steps))
 links=''.join(f'<li><a href="{e(url)}">{e(label)}</a></li>' for url,label in refs)
 summary=''.join(f'<dt><strong>{e(step[0])}</strong></dt><dd>{e(step[3])}</dd>' for step in steps)
 intro=pic(f'{n}-hero',heroes[n-done-1],'Unità adatta al confronto visivo, esempio generico')
 articles.append(f'''<article id="{id}" class="plate" hidden>
<section class="intro"><p class="kicker">Diagnosi {n:02} / {e(group)}</p><h1 tabindex="-1">{e(title)}</h1><p>{e(clue)}</p></section>
<div class="board"><section class="panel drawing" aria-label="Area di osservazione"><p class="kicker">Dove guardare</p>{intro}<p>Unità indicativa. Per configurazione, tempi e segnali usa il manuale del modello.</p></section>
<section class="panel content" aria-label="Verifiche">
<div class="legend">{nav}</div><p class="kicker" data-out="step"></p><h2 tabindex="-1" data-out="question"></h2>
<div class="step-visuals">{figures}</div><p data-out="check"></p><p class="muted" data-out="why"></p><div class="answers" data-out="options"></div>
<div class="next" data-result hidden aria-live="polite"><p class="kicker">Prossima mossa</p><h3 data-out="resultTitle"></h3><p data-out="resultBody"></p><button data-next type="button">Vai alla verifica successiva</button></div>
<div class="toolbar"><button type="button" data-prev>Indietro</button><button type="button" data-reset>Ricomincia</button></div></section></div>
<p class="warn"><strong>Prima di proseguire:</strong> {e(warning)}</p>
<details class="details"><summary>Sequenza e manuali di riferimento</summary><dl>{summary}</dl><ul>{links}</ul></details></article>''')
s=s.replace('</main><script>',''.join(articles)+'</main><script>',1)
s=s.replace('const data={','const data={\n'+json.dumps(dict(catalog),ensure_ascii=False)[1:-1]+',\n',1)
def label(match):
 old={'tavola-caldo':'Raffreddamento','tavola-freddo':'Raffreddamento','tavola-acqua':'Condensa','tavola-avvio':'Comandi'}
 return f'data-plate-nav="{match[1]}" data-category="{old[match[1]]}" class="catalog-card"'
s=re.sub(r'data-plate-nav="(tavola-(?:caldo|freddo|acqua|avvio))"',label,s)
cats=['Tutte','Raffreddamento','Riscaldamento','Condensa','Rumore','Qualità dell’aria','Comandi']
toolbar='<div class="catalog-tools"><label for="cerca">Cerca un sintomo</label><input id="cerca" type="search" placeholder="Es. ghiaccio, rumore, acqua…"><label for="categoria">Categoria</label><select id="categoria">'+''.join(f'<option>{e(c)}</option>' for c in cats)+'</select><p id="catalog-count" role="status"></p></div>'
s=s.replace('<nav class="plate-nav"',toolbar+'<nav class="plate-nav"',1).replace('</nav><article id="tavola-caldo"',''.join(tabs)+'</nav><article id="tavola-caldo"',1)
s=s.replace('</style>', '''
.catalog-tools{display:grid;grid-template-columns:auto minmax(0,1fr) auto minmax(9rem,auto);align-items:center;gap:.45rem;margin:.75rem 0 .45rem}
.catalog-tools label{font-size:.88rem;font-weight:750}.catalog-tools input,.catalog-tools select{font:inherit;min-height:44px;width:100%;border:1px solid #90b4cc;border-radius:.5rem;padding:.4rem .5rem;background:#fff;color:#102b4b}
#catalog-count{grid-column:1/-1;color:#31546d;font-size:.88rem}
.plate-nav{grid-template-columns:repeat(4,minmax(0,1fr))}
.plate-nav button{min-height:46px}
@media(max-width:600px){.catalog-tools{grid-template-columns:1fr 1fr}.catalog-tools label{grid-row:1}.catalog-tools label[for=categoria]{grid-column:2}.catalog-tools select{grid-row:2;grid-column:2}.plate-nav{grid-template-columns:repeat(2,minmax(0,1fr))}}
#catalog-count:empty{display:none}.details dd{margin:.22rem 0 .55rem}
</style>''',1)
script='''<script>
(()=>{
 const input=document.getElementById('cerca'),filter=document.getElementById('categoria'),count=document.getElementById('catalog-count');
 const buttons=[...document.querySelectorAll('.catalog-card')];
 const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').trim();
 const refresh=()=>{
  const terms=norm(input.value).split(/\\s+/).filter(Boolean);
  let matches=0;
  for(const b of buttons){
   const text=norm(b.textContent+' '+b.dataset.category);
   const ok=(filter.value==='Tutte'||b.dataset.category===filter.value)&&terms.every(x=>text.includes(x));
   b.hidden=!ok;matches+=Number(ok);
  }
  count.textContent=matches===0?'Nessun sintomo corrispondente.':matches+' '+(matches===1?'diagnosi trovata':'diagnosi trovate');
 };
 input.addEventListener('input',refresh);filter.addEventListener('change',refresh);refresh();
})();
</script>'''
s=s.replace('</body>',script+'</body>')
assert s.count('data-plate-nav=')==10 and s.count('data-visual=')==30
(p/'Aura-Assist-catalogo-10.html').write_text(s,encoding='utf-8')

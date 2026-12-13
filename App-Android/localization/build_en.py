"""Build the English catalogue using the same artwork and source URLs as Italian."""
import json,re
from html import escape
from pathlib import Path
p=Path(__file__).resolve().parent
a=p.parent
original=(a/'assets/catalogo-15.html').read_text(encoding='utf-8')
header=original.split('<main>',1)[0].replace('lang="it"','lang="en"').replace('Diagnosi visive','Visual diagnostics')
header=re.sub(r'<title>.*?</title>','<title>Aura Assist · Illustrated diagnostics</title>',header,count=1)
defs=re.search(r'<main>(<svg[^>]*>.*?</defs></svg>)',original,re.S)[1]
plates=re.findall(r'<article id="([^"]+)"[^>]*>(.*?)</article>',original,re.S)
blocks=re.split(r'\n\s*\n',(p/'catalogue-en.txt').read_text(encoding='utf-8').strip())
assert len(blocks)==len(plates)==15
records=[]
for (ident,old),block in zip(plates,blocks):
 rows=[line.split('|') for line in block.splitlines() if line.strip()]
 title,category,summary,warning=rows.pop(0)
 steps=[]
 for label,one,two in rows:
  if two in ('-','1','2','3'):
   assert steps
   steps[-1]['answers'].append([label,one,None if two=='-' else int(two)-1])
  else: steps.append(dict(label=label,question=one,check=two,answers=[]))
 assert len(steps)==3 and all(s['answers'] for s in steps),(title,steps)
 assert all(go is None or i<go<3 for i,s in enumerate(steps) for _,_,go in s['answers'])
 svgs=re.findall(r'<figure[^>]*>(<svg\b.*?</svg>)',old,re.S)
 assert len(svgs)==3,(title,len(svgs))
 hero=re.search(r'<section class="panel drawing".*?(<svg\b.*?</svg>)',old,re.S)[1]
 svglabel=lambda s,label: re.sub(r'aria-label="[^"]*"',lambda _: 'aria-label="'+escape(label)+'"',s,count=1)
 refs=list(dict.fromkeys(re.findall(r'<a href="(https://[^"]+)"',old)))
 records.append(dict(id=ident,title=title,group=category,summary=summary,warning=warning,steps=steps,
  figures=[svglabel(s,steps[i]['label']) for i,s in enumerate(svgs)],
  hero=svglabel(hero,'Generic example of the unit'),refs=refs))
assert sum(len(s['answers']) for r in records for s in r['steps'])==98
body=r'''
<section class="catalog-tools"><label for="find">Find a symptom</label><input id="find" type="search" placeholder="E.g. ice, airflow, noise…"><label for="category">Category</label><select id="category"></select><p id="count" role="status"></p></section>
<nav class="plate-nav" aria-label="Select a diagnosis" id="catalog"></nav><div id="view"></div>
<script>
const data=__ENGLISH_DATA__;
const g=id=>document.getElementById(id);
const e=v=>String(v).replace(/[&<>"']/g,x=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[x]));
let ci=0, step=0;
const readings=['',''];
const cats=['All',...new Set(data.map(d=>d.group))];
g('category').innerHTML=cats.map(x=>'<option>'+e(x)+'</option>').join('');
const norm=x=>x.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim();
function filter(){
 const terms=norm(g('find').value).split(/\s+/).filter(Boolean);
 const visible=data.map((d,i)=>[d,i]).filter(([d])=>(g('category').value==='All'||g('category').value===d.group)&&terms.every(x=>norm(d.title+' '+d.group).includes(x)));
 g('catalog').innerHTML=visible.map(([d,i])=>'<button type="button" class="catalog-card" data-en-case="'+i+'" aria-pressed="'+(i===ci)+'">'+e(d.title)+'</button>').join('');
 g('count').textContent=visible.length ? visible.length+(visible.length===1?' diagnosis found':' diagnoses found'):'No matching symptoms.';
 g('catalog').querySelectorAll('button').forEach(b=>b.onclick=()=>{ci=Number(b.dataset.enCase);step=0;filter();render();g('case-title').focus();});
}
function calc(){
 const vals=readings.map(v=>/^[+-]?\d+(?:[.,]\d+)?$/.test(v.trim())?Number(v.trim().replace(',','.')):NaN);
 g('delta').textContent=vals.every(Number.isFinite)
  ? 'Difference (return minus supply): '+new Intl.NumberFormat('en',{maximumFractionDigits:2}).format(vals[0]-vals[1])+' °C'
  : 'Enter both temperatures to calculate the difference.';
}
function setStep(j){step=j;render();g('check-title').focus();}
function render(){
 const d=data[ci], v=d.steps[step], measure=ci===1&&step>0;
 g('view').innerHTML=`
 <article class="plate">
 <section class="intro"><p class="kicker">Diagnosis ${String(ci+1).padStart(2,'0')} / ${e(d.group)}</p>
 <h1 id="case-title" tabindex="-1">${e(d.title)}</h1><p>${e(d.summary)}</p></section>
 <div class="board"><section class="panel drawing" aria-label="Inspection area"><p class="kicker">Where to look</p>${d.hero}
 <p>Generic illustration. Consult the manual for the exact model and installation.</p></section>
 <section class="panel content" aria-label="Checks">
 <div class="legend">${d.steps.map((x,j)=>`<button type="button" data-j="${j}" aria-pressed="${j===step}">${j+1} · ${e(x.label)}</button>`).join('')}</div>
 <p class="kicker" id="step-label">Check ${step+1} of 3</p><h2 id="check-title" tabindex="-1">${e(v.question)}</h2>
 <div class="step-visuals"><figure class="primo-piano">${d.figures[step]}<figcaption>${e(v.label)}<span class="didascalia-nota">Illustration for orientation, not a model-specific drawing.</span></figcaption></figure></div>
 <p>${e(v.check)}</p>
 ${measure?`<div class="measurement"><div class="measure-grid"><label>Return (°C)<input id="return" inputmode="decimal" value="${e(readings[0])}"></label>
 <label>Supply (°C)<input id="supply" inputmode="decimal" value="${e(readings[1])}"></label></div><p id="delta" role="status"></p><p>No universal pass or fail threshold is applied.</p></div>`:''}
 <div class="answers">${v.answers.map((x,j)=>`<button type="button" data-res="${j}">${e(x[0])}</button>`).join('')}</div>
 <div class="next" id="outcome" hidden aria-live="polite"><p class="kicker">Next check</p><p id="action"></p><button id="next" type="button">Continue</button></div>
 <div class="toolbar"><button id="back" type="button" ${step?'':'disabled'}>Back</button><button id="reset" type="button">Start again</button></div>
 </section></div><p class="warn"><strong>Before proceeding: </strong>${e(d.warning)}</p>
 <details class="details"><summary>Checks and manufacturer references</summary><ol>${d.steps.map(s=>'<li>'+e(s.question)+'</li>').join('')}</ol>
 <ul>${d.refs.map((u,j)=>'<li><a href="'+e(u)+'">Reference '+(j+1)+' · '+e(new URL(u).hostname)+'</a></li>').join('')}</ul></details></article>`;
 g('view').querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>setStep(Number(b.dataset.j)));
 g('view').querySelectorAll('[data-res]').forEach(b=>b.onclick=()=>{
  const [,action,dest]=v.answers[Number(b.dataset.res)];
  g('action').textContent=action;g('outcome').hidden=false;g('next').hidden=dest===null;
  g('next').onclick=()=>{if(dest!==null)setStep(dest);};
 });
 g('back').onclick=()=>{if(step>0)setStep(step-1);};
 g('reset').onclick=()=>setStep(0);
 if(measure){['return','supply'].forEach((id,i)=>g(id).addEventListener('input',()=>{readings[i]=g(id).value;calc();}));calc();}
}
g('find').addEventListener('input',filter);g('category').addEventListener('change',filter);filter();render();
</script>
'''.replace('__ENGLISH_DATA__',json.dumps(records,ensure_ascii=False).replace('</','<\\/'))
# Images with in-image text in the original environment comparison are labelled
# in English in an accessible caption. Keep the diagram itself intact.
body=body.replace("e(v.label)}<span","e(ci===0&&step===0?'Top view: free discharge (left) and possible recirculation near an obstruction (right).':v.label)}<span")
(a/'assets/catalogo-15-en.html').write_text(header+'<main>'+defs+body+'</main></body></html>',encoding='utf-8')
print('15 English diagnoses, 45 checks, 98 outcomes.')
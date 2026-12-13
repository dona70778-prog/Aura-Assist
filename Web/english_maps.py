"""Generate web-only English map editions from the maintained English diagnoses."""
import json,re
from html import escape
from pathlib import Path
from bs4 import BeautifulSoup

# In the same A–D order as the pointers on the original artwork.
LABELS=[
'Fan|Coil|Control board|Compressor',
'Return grille|Coil|Supply outlet|Fan',
'Drain pan|Drain hose|Slope|Drain outlet',
'Return grille|Supply outlet|Status light',
'Outdoor coil|Outdoor fan|Compressor|Reversing valve',
'Coil (evaporator)|Fan|Drain base|Temperature sensor',
'Coil|Pipe joints|Base tray|Base drain',
'Outdoor fan|Compressor|Vibration mounts|Refrigerant pipes',
'Filters|Coil|Drain pan|Electrical components',
'Remote control|Receiver|Unit light|Other controller',
'Room thermometer|Supply outlet|Fan speed display|Outdoor unit',
'Control symbols|Unit light|Supply outlet|Active mode',
'Horizontal vane|Direction control|Side vanes|Active mode',
'Outdoor unit|Unit 1 control|Unit 2 control|Standby light',
'Controller timer|Indoor unit status|Clock / power|Other controller',
]
DETAILS=[
'Circulates air.|Rejects heat outdoors.|Manages controls and protection.|Circulates refrigerant.',
'Room air enters here.|Transfers heat between air and refrigerant.|Conditioned air leaves here.|Moves room air through the unit.',
'Collects condensate.|Carries water away.|The route affects drainage.|Visible end of the drain.',
'Room air enters here.|Check for airflow without reaching inside.|Record the visible pattern.',
'Exchanges heat outdoors.|Moves outdoor air.|Circulates refrigerant.|Reverses the refrigerant circuit.',
'Where frost may form in heating.|Moves air across the coil.|Check where meltwater goes.|Sensor position depends on the model.',
'Water may collect here during heating and defrost.|Note whether water is actually at a joint.|Collects water below the unit.|Check the visible discharge path.',
'Listen from a safe distance.|Note when the noise starts.|Check for visible signs of vibration only.|Observe without touching.',
'Check the user-accessible filter condition.|Its layout depends on the model.|Collects water in cooling.|Do not open electrical covers.',
'Display, buttons and battery compartment.|Receives the infrared signal on applicable models.|May indicate reception or status.|Compare only if compatible.',
'Use a representative measurement location.|Observe the airflow from outside.|Compare requested and observed speed.|Observe its behaviour from a safe distance.',
'Check the meaning in the manual.|Look for the expected response.|Observe airflow from outside.|Some modes manage fan speed automatically.',
'Directs air up and down.|Check what the selected function controls.|Direct air sideways on applicable units.|Some modes restrict movement.',
'Shared by the connected indoor units.|Record the mode it requests.|Compare its mode with the first unit.|Identify the exact light pattern.',
'Check saved schedules.|Observe whether the unit actually started.|Note the time and any reported power event.|Check authorised controllers and schedules.',
]
def nav(home, other, lang):
    return (f'<nav class="web-lang" aria-label="{"Language" if lang=="en" else "Lingua"}" '
            'style="max-width:1200px;margin:0 auto;padding:0 18px;font:700 16px system-ui;display:flex;gap:18px;flex-wrap:wrap">'
            f'<a style="color:#165a7d;display:inline-flex;min-height:44px;align-items:center" href="{home}">&larr; Aura Assist</a>'
            f'<a style="color:#165a7d;display:inline-flex;min-height:44px;align-items:center" href="{other}" '
            f'hreflang="{ "it" if lang=="en" else "en" }" data-language="{ "it" if lang=="en" else "en" }">'
            f'{"Italiano" if lang=="en" else "English"}</a></nav>'
            f'<script defer src="{home}language.js"></script>')

def read_cases(catalog):
    m=re.search(r'const data\s*=\s*(\[.*\]);',catalog.read_text(encoding='utf-8'))
    data=json.loads(m[1])
    assert [d['id'] for d in data]==['tavola-caldo','tavola-freddo','tavola-acqua','tavola-avvio']+[f'tavola-{i:02}' for i in range(5,16)]
    return data

def generate(folder, output, cases):
    for i,d in enumerate(cases,1):
        n=f'{i:02}'
        raw=(folder/f'{n}.html').read_text(encoding='utf-8')
        soup=BeautifulSoup(raw,'html.parser')
        img=soup.select_one('.stage img')['src']
        labels=LABELS[i-1].split('|')
        details=DETAILS[i-1].split('|')
        chips=soup.select('.stage .chip')
        assert len(chips)==len(labels)==len(details)
        leaders=re.search(r'<svg class="leaders".*?</svg>',raw,re.S)[0]
        legend=''.join(f'<div class="chip" aria-hidden="true" style="{escape(chip["style"])}">'
                       f'<div class="k"><i>{chr(65+j)}</i>{escape(label)}</div><div class="d">{escape(detail)}</div></div>'
                       for j,(chip,label,detail) in enumerate(zip(chips,labels,details)))
        pins=''.join(f'<span role="listitem"><i aria-hidden="true">{chr(65+j)}</i>{escape(label)}</span>' for j,label in enumerate(labels))
        cards=[]
        checks=[]
        originals=soup.select('.cards .card')
        assert len(originals)==len(d['steps'])==3
        for j,(original,step) in enumerate(zip(originals,d['steps']),1):
            photo=original.select_one('img')
            media=f'<img src="{escape(photo["src"])}" alt="">' if photo else '<span>OBSERVE</span>'
            cards.append(f'<article class="card"><div class="ph{" code" if not photo else ""}">{media}<span class="n" aria-hidden="true">{j}</span></div>'
                         f'<div class="body"><div class="lead">{escape(step["label"])}</div><h4>{escape(step["question"])}</h4>'
                         f'<p>{escape(step["check"])}</p></div></article>')
            checks.extend(f'<tr><td><strong>{j} · {escape(step["label"])}</strong><br>{escape(clue)}</td><td>{escape(action)}</td></tr>'
                          for clue,action,_ in step['answers'])
        links=' · '.join(f'<a href="{escape(url)}">Manufacturer reference {j}</a>' for j,url in enumerate([u for u in d['refs'] if 'instagram.com' not in u],1))
        css=soup.style.decode_contents()
        title=escape(d['title']); group=escape(d['group'])
        (output/f'{n}-en.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#102b4b">
<title>Aura Assist · {title}</title><style>{css}
.chip .k{{overflow-wrap:anywhere}} .card p, td{{overflow-wrap:break-word}} .wrap a{{color:#165a7d}}
</style></head><body>
{nav('../',f'{n}.html','en')}
<div class="top"><div class="top-in"><div class="num">{n}</div><div class="brand">Aura Assist<span class="long"> · Technical maps</span></div><div class="tag">{group}</div></div></div>
<main class="wrap"><header class="masthead">
<p class="kicker">Map {n} / {group}</p><h1>{title}</h1><div class="rule"></div></header>
<section class="panel yellow"><h2>Key clue</h2><p>{escape(d['summary'])}</p></section>
<div class="sect"><h3>A · What to look at</h3></div>
<div class="stage"><img src="{escape(img)}" alt="Generic component illustration. Lettered labels follow.">{leaders}{legend}
<div class="pins" role="list" aria-label="Components and observation points">{pins}</div>
<p class="cap">Indicative layout, not a manufacturer drawing. Use the manual for the exact model.</p></div>
<div class="sect"><h3>B · Three illustrated checks</h3></div><div class="cards">{''.join(cards)}</div>
<div class="sect"><h3>C · From the clue to the next check</h3></div>
<div class="tablebox"><table><thead><tr><th scope="col">If you observe</th><th scope="col">Next check</th></tr></thead><tbody>{''.join(checks)}</tbody></table></div>
<div class="warn"><div class="badge">Before replacing parts</div><p>{escape(d['warning'])}</p></div>
<div class="foot"><span>{links}</span><a class="back" href="index-en.html">&larr; All maps</a></div>
</main></body></html>''',encoding='utf-8')
    raw=(folder/'index.html').read_text(encoding='utf-8')
    css=BeautifulSoup(raw,'html.parser').style.decode_contents()
    cards=''.join(f'<a href="{j:02}-en.html" data-testo="{escape(d["title"]+" "+d["group"])}"><div class="n">Map {j:02} · {escape(d["group"])}</div><h3>{escape(d["title"])}</h3><div class="a">Illustrated checks and next steps</div></a>' for j,d in enumerate(cases,1))
    (output/'index-en.html').write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#102b4b"><title>Aura Assist · Visual maps</title>
<style>{css}</style></head><body>
{nav('../','index.html','en')}
<div class="top"><div class="top-in"><div class="num">AA</div><div class="brand">Aura Assist<span class="long"> · Visual maps</span></div><div class="tag">From symptom to check</div></div></div>
<main class="wrap"><header class="masthead"><p class="kicker">Illustrated technical sheets</p><h1>Visual maps</h1><div class="rule"></div>
<p class="sub">Start with the symptom, look at the detail, then choose the next check.</p></header>
<div class="find"><label for="q" style="position:absolute;left:-9999px">Find a symptom</label><input id="q" type="search" placeholder="Find a symptom or category" autocomplete="off"></div>
<div class="idx" id="idx">{cards}</div><p class="empty" id="empty" hidden>No results. Try another word.</p>
<div class="foot"><span>Aura Assist · Online and offline</span><span>Generic maps. Follow the exact model manual for measurements and procedures.</span></div>
</main><script>
const q=document.getElementById('q');
const cards=[...document.querySelectorAll('.idx a')];
q.addEventListener('input',()=>{{
 const tokens=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean);
 let count=0;
 for(const card of cards){{
  const match=tokens.every(x=>card.dataset.testo.toLowerCase().includes(x));
  card.hidden=!match;
  card.style.display=match?'':'none';
  if(match)count++;
 }}
 document.getElementById('empty').hidden=count>0;
}});
</script></body></html>''',encoding='utf-8')

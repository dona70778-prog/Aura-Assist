"""Genera Prototipo/Aura-Assist-stile-inverter-03.html.

Riusa lo spaccato e i primi piani gia' presenti nel sorgente SVG approvato
(Aura-Assist-acqua-realistico.svg), senza ritagli manuali: le immagini
vengono estratte dal file e incorporate.
Uso: python genera_stile_03.py
"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SVG = ROOT / "Tavole" / "Sorgenti" / "Aura-Assist-acqua-realistico.svg"
OUT = ROOT / "Prototipo" / "Aura-Assist-stile-inverter-03.html"

svg_text = SVG.read_text(encoding="utf-8")
found = re.findall(r'<image[^>]*?href="data:image/(\w+);base64,([^"]+)"', svg_text)
if len(found) < 4:
    raise SystemExit(f"Immagini attese: 4, trovate: {len(found)}")

def uri(index: str) -> str:
    ext, b64 = found[int(index)]
    mime = "jpeg" if ext == "jpeg" else ext
    return f"data:image/{mime};base64,{b64}"

# Indici come nella demo: 0=logo, 1=spaccato, 2=primo piano 1, 3=primo piano 2
IMG_CUTAWAY = uri("1")
IMG_DRIP = uri("2")       # punto goccia sotto lo split
IMG_PIPE = uri("3")       # tratto tubo scarico

# Per il terzo passaggio (terminale scarico) usiamo un diagramma SVG inline
# come la card "CODICE" della demo, invece di una foto.

ICON_BOOK = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H11v16H6.5'
             'A2.5 2.5 0 0 0 4 21.5zM20 5.5A2.5 2.5 0 0 0 17.5 3H13v16h4.5A2.5 2.5 0 0 1 20 21.5z"'
             ' fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>')
ICON_BULB = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9'
             'c.5.4.8 1 .8 1.6V17h5.4v-1.5c0-.6.3-1.2.8-1.6A6 6 0 0 0 12 3z" fill="none"'
             ' stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ICON_GEAR = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3.2" fill="none"'
             ' stroke="currentColor" stroke-width="1.8"/><path d="M12 2.8v2.4M12 18.8v2.4M3.6 12H6M18 12h2.4'
             'M6.1 6.1l1.7 1.7M16.2 16.2l1.7 1.7M17.9 6.1l-1.7 1.7M7.8 16.2l-1.7 1.7" fill="none"'
             ' stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>')
ICON_SEARCH = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6" fill="none"'
               ' stroke="currentColor" stroke-width="1.9"/><path d="M15 15l5 5" fill="none" stroke="currentColor"'
               ' stroke-width="1.9" stroke-linecap="round"/></svg>')
ICON_CHECK = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5" fill="none"'
              ' stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ICON_ALERT = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5l9 16H3z" fill="none"'
              ' stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
              '<path d="M12 9.5v4.2M12 16.6v.2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>')
ICON_TABLE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="4.5" width="17" height="15" rx="2"'
              ' fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M3.5 9.5h17M9.5 9.5v10"'
              ' fill="none" stroke="currentColor" stroke-width="1.7"/></svg>')
ICON_BOLT = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2.5L5.5 13.5H11l-1 8 8-11.5h-5.5z"'
             ' fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>')

HTML = """<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aura Assist · Mappa 03 · Gocciola dallo split</title>
<style>
  :root{
    --navy:#0b2135; --navy-2:#123a58; --bar-a:#0d2a45; --bar-b:#1c628f;
    --ice:#eef6fa; --frost:#f6fbfd; --line:#d3e2ec; --ink:#12314a;
    --muted:#5b7488; --azure:#2f8fbf; --azure-soft:#dceff8;
    --yellow:#f5c518; --yellow-bg:#fff8dd; --yellow-line:#e9bf37;
    --green:#17945a; --green-bg:#eefaf3; --green-line:#b7e3c9;
    --red:#cf4a3c;
    --shadow:0 8px 24px rgba(11,33,53,.07);
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--ice);color:var(--ink);
       font-family:"Segoe UI",Inter,system-ui,-apple-system,sans-serif;
       font-size:16px;line-height:1.5;-webkit-font-smoothing:antialiased}
  h1,h2,h3,h4{margin:0;font-weight:800;letter-spacing:-.015em;color:var(--navy);line-height:1.1}
  p{margin:0}
  .wrap{max-width:1180px;margin:0 auto;padding:0 18px 56px}

  /* --- testata --- */
  .top{background:linear-gradient(115deg,#0c2740 0%,#14507a 58%,#2a83b4 100%);
       color:#fff;border-radius:0 0 20px 20px;box-shadow:var(--shadow)}
  .top-in{max-width:1180px;margin:0 auto;padding:16px 18px;display:flex;align-items:center;gap:14px}
  .num{flex:0 0 auto;width:62px;height:52px;border-radius:12px;background:#fff;color:var(--navy);
       display:grid;place-items:center;font-size:26px;font-weight:900;letter-spacing:-.03em}
  .brand{font-size:12.5px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;opacity:.92}
  .tag{margin-left:auto;font-size:11.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;
       border:1.5px solid rgba(255,255,255,.55);border-radius:999px;padding:7px 13px;white-space:nowrap}

  header.masthead{padding:26px 0 6px}
  h1{font-size:clamp(30px,5.2vw,54px);letter-spacing:-.03em}
  .rule{height:7px;border-radius:999px;margin:14px 0 12px;
        background:linear-gradient(90deg,#123a58 0%,#2f8fbf 45%,#8fd3ef 100%)}
  .sub{font-size:clamp(15px,2vw,19px);color:var(--muted);font-weight:600}

  /* --- riga introduzione --- */
  .intro{display:grid;grid-template-columns:1.1fr 1.4fr 1fr;gap:14px;margin-top:22px;align-items:stretch}
  .panel{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 17px;box-shadow:var(--shadow)}
  .panel{display:flex;flex-direction:column}
  .panel h4{font-size:16px;display:flex;align-items:center;gap:9px;margin-bottom:8px}
  .ico{width:30px;height:30px;border-radius:9px;display:grid;place-items:center;flex:0 0 auto}
  .ico svg{width:18px;height:18px;display:block}
  .ico.navy{background:var(--navy);color:#fff}
  .ico.gold{background:var(--yellow);color:var(--navy)}
  .panel p{font-size:14.5px}
  .panel .hint{color:var(--muted);font-size:13px;margin-top:auto;padding-top:10px}
  .cut{background:linear-gradient(180deg,#ffffff,#eef7fb);border:1px solid var(--line);border-radius:18px;
       display:grid;place-items:center;padding:6px;box-shadow:var(--shadow);overflow:hidden}
  .cut img{width:100%;height:100%;object-fit:contain;max-height:250px;display:block}
  .yellow{background:var(--yellow-bg);border:1.6px solid var(--yellow-line)}
  .yellow h4{color:var(--navy)}
  .yellow .ico{background:var(--yellow)}
  b,strong{color:var(--navy)}

  /* --- barra di sezione --- */
  .sect{display:flex;align-items:center;gap:12px;margin:30px 0 12px;color:#fff;
        background:linear-gradient(100deg,var(--bar-a),var(--bar-b));
        border-radius:12px;padding:10px 14px;box-shadow:0 4px 14px rgba(11,33,53,.18)}
  .sect .sq{width:34px;height:34px;border-radius:9px;background:rgba(255,255,255,.15);
            display:grid;place-items:center;flex:0 0 auto}
  .sect .sq svg{width:19px;height:19px;color:#fff}
  .sect h3{color:#fff;font-size:clamp(15px,2vw,19px);letter-spacing:-.01em}

  /* --- spaccato --- */
  .stage{position:relative;background:linear-gradient(180deg,#ffffff,#f0f8fc);border:1px solid var(--line);
         border-radius:18px;padding:10px;box-shadow:var(--shadow)}
  .stage img{width:100%;display:block;border-radius:12px}
  .leaders{position:absolute;inset:10px;width:calc(100% - 20px);height:calc(100% - 20px);pointer-events:none}
  .leader{stroke:#d9a916;stroke-width:2.4;fill:none}
  .dot{fill:var(--yellow);stroke:#0b2135;stroke-width:2}
  .chip{position:absolute;background:var(--yellow-bg);border:1.6px solid var(--yellow-line);border-radius:10px;
        padding:7px 10px;max-width:200px;box-shadow:0 3px 10px rgba(11,33,53,.12)}
  .chip .k{display:flex;align-items:center;gap:6px;font-size:13.5px;font-weight:800;color:var(--navy);line-height:1.25}
  .chip .k i{width:18px;height:18px;border-radius:50%;background:var(--navy);color:#fff;font-style:normal;
             font-size:11px;display:grid;place-items:center;font-weight:800}
  .chip .d{font-size:12px;color:#3f5c72;margin-top:2px}
  .cap{font-size:12.5px;color:var(--muted);margin:9px 2px 0}
  .pins{display:none}

  /* --- confronto --- */
  .compare{display:grid;grid-template-columns:1fr 1fr;gap:14px}
  .view{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px;box-shadow:var(--shadow)}
  .view h4{font-size:15px;margin-bottom:6px}
  .view svg{width:100%;height:auto;display:block}
  .view p{font-size:13px;color:var(--muted);margin-top:6px}
  .note{font-size:12.5px;color:var(--muted);margin-top:10px;background:#eaf4f9;border-radius:10px;padding:9px 12px}

  /* --- verifiche --- */
  .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
  .card{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:var(--shadow);
        display:flex;flex-direction:column}
  .card .ph{position:relative;aspect-ratio:3/2;background:#eaf4f9;overflow:hidden}
  .card .ph img{width:100%;height:100%;object-fit:cover;object-position:50% 42%;display:block}
  .card .ph.tall img{object-position:50% 58%}
  .card .ph .n{position:absolute;left:9px;top:9px;width:26px;height:26px;border-radius:50%;background:var(--navy);
               color:#fff;font-size:13px;font-weight:800;display:grid;place-items:center;border:2px solid #fff}
  .card .body{padding:12px 13px 14px}
  .card h4{font-size:15.5px;margin-bottom:3px}
  .card .lead{font-size:12px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:var(--azure);margin-bottom:5px}
  .card p{font-size:13.5px;color:#3f5c72}
  .card .code{display:grid;place-items:center;height:100%;background:linear-gradient(180deg,#123a58,#0b2135)}
  .card .code span{background:#0f2c44;border:2px solid #3d7597;border-radius:8px;color:#8fe3c6;
                   font-family:ui-monospace,Consolas,monospace;font-size:15px;letter-spacing:.16em;padding:7px 14px}

  /* --- tabella --- */
  .tablebox{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:var(--shadow)}
  table{width:100%;border-collapse:collapse;font-size:14px}
  thead th{background:#0f3352;color:#fff;text-align:left;padding:11px 14px;font-size:12.5px;
           letter-spacing:.08em;text-transform:uppercase}
  tbody td{padding:11px 14px;border-top:1px solid var(--line);vertical-align:top}
  tbody tr:nth-child(even){background:#f4fafd}
  tbody td:first-child{width:38%;font-weight:700;color:var(--navy)}
  tbody td:last-child{color:#3f5c72}

  /* --- checklist --- */
  .checks{display:grid;grid-template-columns:1.25fr 1fr;gap:14px;margin-top:14px}
  .green{background:var(--green-bg);border:1.5px solid var(--green-line)}
  .green ul{list-style:none;margin:6px 0 0;padding:0}
  .green li{display:flex;gap:9px;align-items:flex-start;font-size:13.8px;color:#20463a;margin-top:8px}
  .green li svg{width:17px;height:17px;color:var(--green);flex:0 0 auto;margin-top:2px}

  /* --- avvertenza --- */
  .warn{display:flex;gap:14px;align-items:center;margin-top:20px;background:var(--yellow-bg);
        border:1.8px solid var(--yellow-line);border-radius:14px;padding:12px 14px}
  .warn .badge{display:flex;align-items:center;gap:8px;font-weight:900;color:var(--navy);
               text-transform:uppercase;letter-spacing:.03em;font-size:14px;white-space:nowrap}
  .warn .badge svg{width:21px;height:21px;color:#b07d00}
  .warn p{font-size:13.5px;color:#3f4a53;border-left:1.5px solid var(--yellow-line);padding-left:14px}
  .foot{margin-top:18px;font-size:12.5px;color:var(--muted);display:flex;flex-wrap:wrap;gap:6px 18px}

  @media (max-width:560px){
    .top-in{gap:10px;padding:12px 14px}
    .num{width:50px;height:44px;font-size:22px;border-radius:10px}
    .brand{font-size:10px;letter-spacing:.1em;line-height:1.3}
    .brand .long{display:none}
    .tag{font-size:9.5px;padding:5px 9px;letter-spacing:.08em}
    table{font-size:12.8px}
    thead th{padding:9px 10px;font-size:11px}
    tbody td{padding:9px 10px}
    tbody td:first-child{width:40%}
  }

  /* --- telefono --- */
  @media (max-width:880px){
    .intro,.compare,.cards,.checks{grid-template-columns:1fr}
    .chip,.leaders{display:none}
    .pins{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
    .pins span{display:inline-flex;align-items:center;gap:6px;background:var(--yellow-bg);
               border:1.4px solid var(--yellow-line);border-radius:999px;padding:5px 10px;font-size:12.5px;
               font-weight:700;color:var(--navy)}
    .pins i{width:18px;height:18px;border-radius:50%;background:var(--navy);color:#fff;font-style:normal;
            font-size:11px;display:grid;place-items:center;font-weight:800}
    .top{border-radius:0 0 14px 14px}
    .warn{flex-direction:column;align-items:flex-start}
    .warn p{border-left:0;border-top:1.5px solid var(--yellow-line);padding:10px 0 0}
    tbody td:first-child{width:44%}
  }
</style>
</head>
<body>

<div class="top">
  <div class="top-in">
    <div class="num">03</div>
    <div class="brand">Aura Assist<span class="long"> · Mappa tecnica</span></div>
    <div class="tag">Condensa</div>
  </div>
</div>

<div class="wrap">

  <header class="masthead">
    <h1>Gocciola dallo split</h1>
    <div class="rule"></div>
    <p class="sub">Unità interna · dal sintomo alla prossima osservazione</p>
  </header>

  <div class="intro">
    <section class="panel">
      <h4><span class="ico navy">__BOOK__</span>Cosa descrive</h4>
      <p>L'acqua compare sotto lo split, lungo il tubo o solo allo scarico esterno. La tavola indica <b>dove guardare</b>, non quale pezzo sostituire.</p>
      <p class="hint">Tavola generica: non è lo schema di un costruttore.</p>
    </section>
    <div class="cut"><img src="__CUT__" alt="Spaccato dell'unità interna: bacinella, tubo di scarico e percorso condensa"></div>
    <section class="panel yellow">
      <h4><span class="ico">__BULB__</span>Indizio chiave</h4>
      <p>Il punto visibile della perdita può essere lontano dall'origine. Risali il percorso senza aprire lo split.</p>
      <p class="hint">Se l'acqua è solo al terminale esterno, verifica pendenza e immersione.</p>
    </section>
  </div>

  <div class="sect"><span class="sq">__GEAR__</span><h3>A · Riconosci i componenti nello spaccato</h3></div>

  <div class="stage">
    <img src="__CUT__" alt="Spaccato realistico dell'unità interna con i punti da osservare">
    <svg class="leaders" viewBox="0 0 1200 800" preserveAspectRatio="none" aria-hidden="true">
      <path class="leader" d="M180 180 L260 240 L380 320"/>
      <circle class="dot" cx="380" cy="320" r="7"/>
      <path class="leader" d="M180 420 L280 480 L420 560"/>
      <circle class="dot" cx="420" cy="560" r="7"/>
      <path class="leader" d="M980 200 L920 280 L840 360"/>
      <circle class="dot" cx="840" cy="360" r="7"/>
      <path class="leader" d="M980 480 L900 540 L820 600"/>
      <circle class="dot" cx="820" cy="600" r="7"/>
    </svg>
    <div class="chip" style="left:2%;top:12%"><div class="k"><i>A</i>Bacinella</div><div class="d">Raccoglie la condensa.</div></div>
    <div class="chip" style="left:2%;top:50%"><div class="k"><i>B</i>Tubo scarico</div><div class="d">Porta l'acqua all'esterno.</div></div>
    <div class="chip" style="right:1.5%;top:10%"><div class="k"><i>C</i>Pendenza</div><div class="d">Obbligatoria per gravità.</div></div>
    <div class="chip" style="right:1.5%;top:52%"><div class="k"><i>D</i>Terminale</div><div class="d">Libero, non immerso.</div></div>
    <div class="pins">
      <span><i>A</i>Bacinella</span><span><i>B</i>Tubo scarico</span><span><i>C</i>Pendenza</span><span><i>D</i>Terminale</span>
    </div>
    <p class="cap">Disposizione indicativa: non è lo schema di un costruttore.</p>
  </div>

  <div class="sect"><span class="sq">__SEARCH__</span><h3>A1 · Scarico a gravità: corretto vs problematico</h3></div>
  <div class="compare">
    <div class="view">
      <h4>Pendenza corretta, terminale libero</h4>
      <svg viewBox="0 0 320 160" role="img" aria-label="Tubo con pendenza costante verso l'esterno, terminale libero sopra il suolo">
        <rect x="10" y="20" width="300" height="120" rx="8" fill="none" stroke="#d3e2ec" stroke-width="2"/>
        <path d="M30 110 Q160 70 290 30" fill="none" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round"/>
        <path d="M284 24 L296 36 L284 48" fill="none" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <text x="160" y="145" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="11" fill="#5b7488">Acqua defluisce per gravità</text>
        <line x1="290" y1="30" x2="290" y2="60" stroke="#2f8fbf" stroke-width="2" stroke-dasharray="4 4"/>
        <text x="295" y="45" font-family="Segoe UI,sans-serif" font-size="10" fill="#2f8fbf">libero</text>
      </svg>
      <p>Il tubo scende senza contropendenze; l'estremità è a 2–5 cm dal suolo.</p>
    </div>
    <div class="view">
      <h4>Contropendenza o terminale immerso</h4>
      <svg viewBox="0 0 320 160" role="img" aria-label="Tubo con tratto in salita o terminale dentro l'acqua">
        <rect x="10" y="20" width="300" height="120" rx="8" fill="none" stroke="#d3e2ec" stroke-width="2"/>
        <path d="M30 110 Q160 130 290 90" fill="none" stroke="#b5651d" stroke-width="6" stroke-linecap="round"/>
        <path d="M284 84 L296 96 L284 108" fill="none" stroke="#b5651d" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="270" y="90" width="50" height="40" fill="url(#wat)" stroke="#8aa2b3" stroke-width="1.5"/>
        <defs><pattern id="wat" width="8" height="8" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">
          <line x1="0" y1="0" x2="0" y2="8" stroke="#2f8fbf" stroke-width="1.5"/></pattern></defs>
        <text x="160" y="145" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="11" fill="#5b7488">L'acqua ristagna o torna indietro</text>
        <line x1="290" y1="90" x2="290" y2="120" stroke="#b5651d" stroke-width="2" stroke-dasharray="4 4"/>
        <text x="295" y="105" font-family="Segoe UI,sans-serif" font-size="10" fill="#b5651d">immerso</text>
      </svg>
      <p>Una risalita o l'immersione bloccano lo scarico e fanno traboccare la bacinella.</p>
    </div>
  </div>
  <p class="note"><b>Cosa confrontare:</b> percorso reale del tubo e schema d'installazione del modello. Disegno concettuale, non in scala.</p>

  <div class="sect"><span class="sq">__TABLE__</span><h3>B · Tre verifiche, una alla volta</h3></div>
  <div class="cards">
    <article class="card">
      <div class="ph tall"><img src="__DRIP__" alt="Primo piano: goccia sul bordo inferiore dell'unità interna"><span class="n">1</span></div>
      <div class="body">
        <div class="lead">Punto di comparsa</div>
        <h4>Da dove arriva l'acqua?</h4>
        <p>Osserva da fuori: sotto lo split, dietro il passaggio a parete o solo al terminale esterno.</p>
      </div>
    </article>
    <article class="card">
      <div class="ph"><img src="__PIPE__" alt="Primo piano: tratto visibile del tubo di scarico fissato alla parete"><span class="n">2</span></div>
      <div class="body">
        <div class="lead">Percorso del tubo</div>
        <h4>Che cosa si vede sul tubo?</h4>
        <p>Confronta pieghe, pendenza e tratto accessibile con lo schema d'installazione.</p>
      </div>
    </article>
    <article class="card">
      <div class="ph code"><span>TERMINALE</span><span class="n">3</span></div>
      <div class="body">
        <div class="lead">Terminale scarico</div>
        <h4>L'estremità è corretta?</h4>
        <p>Deve essere libera, non immersa, e a distanza dal suolo come prescritto.</p>
      </div>
    </article>
  </div>

  <div class="sect"><span class="sq">__BOLT__</span><h3>C · Se osservi → verifica successiva</h3></div>
  <div class="tablebox">
    <table>
      <thead><tr><th>Se osservi</th><th>Verifica successiva</th></tr></thead>
      <tbody>
        <tr><td>Acqua sotto lo split o a parete</td><td>Interrompi l'uso; registra il punto. La perdita è interna: non riaccendere. Se il percorso è visibile da posizione sicura, annotane la configurazione.</td></tr>
        <tr><td>Acqua solo al terminale esterno</td><td>Verifica che sia il terminale previsto. Se non c'è perdita interna, controlla sul modello dove dovrebbe scaricare la condensa. Passa al punto 3.</td></tr>
        <tr><td>Non si vede da dove arriva</td><td>L'origine non è localizzata. Non aprire lo split per cercarla. Segna luogo e modalità in cui compariva e chiedi una verifica.</td></tr>
        <tr><td>Tubo con contropendenza o pieghe strette</td><td>Correggi il percorso rispettando la pendenza minima del costruttore. Evita curve a raggio troppo piccolo.</td></tr>
        <tr><td>Terminale immerso o troppo alto</td><td>Libera l'estremità; porta il terminale a 2–5 cm dal suolo e lontano da pozzanghere. Se correggi e l'acqua continua, torna al punto 1.</td></tr>
        <tr><td>Scarico a pompa di condensa</td><td>Lo schema a gravità non basta: consulta il manuale del modello per tubi, livelli e allarmi pompa.</td></tr>
      </tbody>
    </table>
  </div>

  <div class="checks">
    <section class="panel green">
      <h4><span class="ico" style="background:#17945a;color:#fff">__CHECK__</span>Da raccogliere prima di decidere</h4>
      <ul>
        <li>__CHECK__<span>Punto esatto dove compare l'acqua (sotto split, parete, terminale).</span></li>
        <li>__CHECK__<span>Modalità in corso (freddo, deumidifica, auto) e orario.</span></li>
        <li>__CHECK__<span>Foto del tratto di tubo accessibile e del terminale.</span></li>
        <li>__CHECK__<span>Modello esatto dell'unità interna per confrontare lo schema scarico.</span></li>
      </ul>
    </section>
    <section class="panel">
      <h4><span class="ico navy">__ALERT__</span>Il limite della tavola</h4>
      <p>Una perdita visibile non identifica da sola la causa (bacinella crepata, tubo staccato, pendenza, pompa, isolante). Se il comportamento si ripete, serve la procedura del modello.</p>
      <p class="hint">Riferimento di struttura: mappa 03 approvata. Dati di modello: manuale del costruttore.</p>
    </section>
  </div>

  <div class="warn">
    <div class="badge">__ALERT__Prima del ricambio</div>
    <p>Una perdita di condensa non prova che la bacinella o la pompa siano rotte. Non smontare lo split e non forzare lo scarico per verificarlo.</p>
  </div>

  <div class="foot">
    <span>Aura Assist · Mappa generica 03</span>
    <span>Stile: riferimento visivo inverter, disegni e testi originali</span>
    <span>Demo di stile, non ancora integrata nei 15 percorsi</span>
  </div>

</div>
</body>
</html>
"""

html = (HTML
        .replace("__CUT__", IMG_CUTAWAY)
        .replace("__DRIP__", IMG_DRIP)
        .replace("__PIPE__", IMG_PIPE)
        .replace("__BOOK__", ICON_BOOK)
        .replace("__BULB__", ICON_BULB)
        .replace("__GEAR__", ICON_GEAR)
        .replace("__SEARCH__", ICON_SEARCH)
        .replace("__TABLE__", ICON_TABLE)
        .replace("__BOLT__", ICON_BOLT)
        .replace("__CHECK__", ICON_CHECK)
        .replace("__ALERT__", ICON_ALERT))

OUT.write_text(html, encoding="utf-8")
print(f"scritto {OUT} ({len(html)//1024} KB)")

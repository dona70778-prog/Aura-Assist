"""Genera Prototipo/Aura-Assist-stile-inverter.html.

Riusa lo spaccato e i primi piani gia' presenti nel sorgente SVG approvato,
senza ritagli manuali: le immagini vengono estratte dal file e incorporate.
Uso: python genera_stile.py
"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SVG = ROOT / "Tavole" / "Sorgenti" / "Aura-Assist-mappa-confronto.svg"
OUT = ROOT / "Prototipo" / "Aura-Assist-stile-inverter.html"

svg_text = SVG.read_text(encoding="utf-8")
found = re.findall(r'<image[^>]*?href="data:image/(\w+);base64,([^"]+)"', svg_text)
if len(found) < 4:
    raise SystemExit(f"Immagini attese: 4, trovate: {len(found)}")

def uri(index: str) -> str:
    ext, b64 = found[int(index)]
    mime = "jpeg" if ext == "jpeg" else ext
    return f"data:image/{mime};base64,{b64}"

IMG_CUTAWAY = uri("1")
IMG_COIL = uri("2")
IMG_FAN = uri("3")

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
<title>Aura Assist · Mappa 01 · Si ferma nelle ore più calde</title>
<style>
  :root{
    --navy:#0b2135; --navy-2:#123a58; --bar-a:#0d2a45; --bar-b:#1c628f;
    --ice:#eef6fa; --frost:#f6fbfd; --line:#d3e2ec; --ink:#12314a;
    --muted:#4a657a; --azure:#2f8fbf; --azure-soft:#dceff8;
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
  .kicker{margin-bottom:8px;font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#1f6f99}
  .intro-p{margin-top:10px;max-width:70ch;font-size:15px;color:#33526b}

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
  .sect .sq{width:40px;height:40px;border-radius:10px;background:rgba(255,255,255,.15);
            display:grid;place-items:center;flex:0 0 auto}
  .sect .sq svg{width:22px;height:22px;color:#fff}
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
  .card .ph .n{position:absolute;left:9px;top:9px;width:30px;height:30px;border-radius:50%;background:var(--navy);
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
    <div class="num">01</div>
    <div class="brand">Aura Assist<span class="long"> · Mappa tecnica</span></div>
    <div class="tag">Raffreddamento</div>
  </div>
</div>

<div class="wrap">

  <header class="masthead">
    <p class="kicker">Diagnosi 01 / Raffreddamento · Arresto sotto carico</p>
    <h1>Si ferma nelle ore più calde</h1>
    <div class="rule"></div>
    <p class="sub">Unità esterna inverter &middot; dal sintomo alla prossima osservazione</p>
    <p class="intro-p">Il locale è ancora caldo quando lo split si arresta. Parti dall'unità esterna: il sole è un indizio, non la diagnosi.</p>
  </header>

  <div class="intro">
    <section class="panel">
      <h4><span class="ico navy">__BOOK__</span>Cosa descrive</h4>
      <p>L'apparecchio si arresta quando fuori fa più caldo, poi riparte da solo. La mappa indica <b>dove guardare</b>, non quale pezzo sostituire.</p>
      <p class="hint">Tavola generica: non è lo schema di un costruttore.</p>
    </section>
    <div class="cut"><img src="__CUT__" alt="Spaccato dell'unità esterna: ventola, batteria, scheda e compressore"></div>
    <section class="panel yellow">
      <h4><span class="ico">__BULB__</span>Indizio chiave</h4>
      <p>L'arresto è il dato da leggere, non ancora il guasto: nessuna conclusione da una sola osservazione.</p>
      <p class="hint">Annota orario, durata e condizione esterna prima di riavviare.</p>
    </section>
  </div>

  <div class="sect"><span class="sq">__GEAR__</span><h3>A &middot; Riconosci i componenti nello spaccato</h3></div>

  <div class="stage">
    <img src="__CUT__" alt="Spaccato realistico dell'unità esterna con i quattro punti da osservare">
    <svg class="leaders" viewBox="0 0 1200 800" preserveAspectRatio="none" aria-hidden="true" focusable="false">
      <path class="leader" d="M238 262 L300 300 L420 398"/>
      <circle class="dot" cx="420" cy="398" r="7"/>
      <path class="leader" d="M262 556 L400 642 L736 620"/>
      <circle class="dot" cx="736" cy="620" r="7"/>
      <path class="leader" d="M958 214 L1010 300 L1102 404"/>
      <circle class="dot" cx="1102" cy="404" r="7"/>
      <path class="leader" d="M938 432 L870 330 L800 232"/>
      <circle class="dot" cx="800" cy="232" r="7"/>
    </svg>
    <div class="chip" aria-hidden="true" style="left:2%;top:16%"><div class="k"><i>A</i>Ventilatore</div><div class="d">Fa circolare l'aria.</div></div>
    <div class="chip" aria-hidden="true" style="left:2%;top:63%"><div class="k"><i>D</i>Compressore</div><div class="d">Fa circolare il refrigerante.</div></div>
    <div class="chip" aria-hidden="true" style="right:1.5%;top:9%"><div class="k"><i>B</i>Batteria</div><div class="d">Cede calore all'esterno.</div></div>
    <div class="chip" aria-hidden="true" style="right:1.5%;top:52%"><div class="k"><i>C</i>Scheda</div><div class="d">Comandi e protezioni.</div></div>
    <div class="pins" role="list">
      <span role="listitem"><i aria-hidden="true">A</i>Ventilatore</span><span role="listitem"><i aria-hidden="true">B</i>Batteria</span><span role="listitem"><i aria-hidden="true">C</i>Scheda</span><span role="listitem"><i aria-hidden="true">D</i>Compressore</span>
    </div>
    <p class="cap">Disposizione indicativa: non è lo schema di un costruttore.</p>
  </div>

  <div class="sect"><span class="sq">__SEARCH__</span><h3>A1 &middot; Dove va a finire l'aria</h3></div>
  <div class="compare">
    <div class="view">
      <h4>Mandata libera</h4>
      <svg viewBox="0 0 320 120" role="img" aria-label="L'aria espulsa si allontana dall'unità">
        <rect x="118" y="34" width="84" height="52" rx="8" fill="#dceff8" stroke="#2f8fbf" stroke-width="2"/>
        <text x="160" y="65" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="13" font-weight="700" fill="#123a58">UNITÀ</text>
        <path d="M14 60 H104" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round"/>
        <path d="M96 48 L112 60 L96 72" fill="none" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M216 60 H300" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round"/>
        <path d="M292 48 L306 60 L292 72" fill="none" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
      <p>L'aria espulsa si allontana senza ostacoli.</p>
    </div>
    <div class="view">
      <h4>Mandata verso un ostacolo</h4>
      <svg viewBox="0 0 320 120" role="img" aria-label="Parte dell'aria può tornare verso la ripresa">
        <rect x="118" y="34" width="84" height="52" rx="8" fill="#dceff8" stroke="#2f8fbf" stroke-width="2"/>
        <text x="160" y="65" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="13" font-weight="700" fill="#123a58">UNITÀ</text>
        <path d="M14 60 H104" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round"/>
        <path d="M216 44 H272" stroke="#b5651d" stroke-width="5" stroke-linecap="round"/>
        <path d="M266 38 L280 44 L266 50" fill="none" stroke="#b5651d" stroke-width="5" stroke-linejoin="round"/>
        <path d="M280 44 C300 20 250 8 196 16" fill="none" stroke="#b5651d" stroke-width="5" stroke-linecap="round"/>
        <path d="M206 9 L192 16 L206 23" fill="none" stroke="#b5651d" stroke-width="5" stroke-linejoin="round"/>
        <rect x="286" y="62" width="18" height="46" fill="url(#h)" stroke="#8aa2b3" stroke-width="1.5"/>
        <defs><pattern id="h" width="6" height="6" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">
          <line x1="0" y1="0" x2="0" y2="6" stroke="#8aa2b3" stroke-width="2"/></pattern></defs>
        <text x="266" y="118" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="10" fill="#5b7488">ostacolo</text>
      </svg>
      <p>Una parte dell'aria può tornare alla ripresa.</p>
    </div>
  </div>
  <p class="note"><b>Cosa confrontare:</b> spazi reali e schema d'installazione del modello. Disegno concettuale, non in scala. Riferimento: <b>Daikin ARXF-F</b>, guida installatore &sect;6.1.1.</p>

  <div class="sect"><span class="sq">__TABLE__</span><h3>B &middot; Tre verifiche, una alla volta</h3></div>
  <div class="cards">
    <article class="card">
      <div class="ph tall"><img src="__COIL__" alt="Primo piano della batteria laterale e dei tubi"><span class="n">1</span></div>
      <div class="body">
        <div class="lead">Passaggio aria</div>
        <h4>Spazi e ostacoli</h4>
        <p>Confronta gli ingombri reali con lo schema d'installazione.</p>
      </div>
    </article>
    <article class="card">
      <div class="ph"><img src="__FAN__" alt="Primo piano della ventola dell'unità esterna"><span class="n">2</span></div>
      <div class="body">
        <div class="lead">Ventilatore</div>
        <h4>Prima o dopo lo stop?</h4>
        <p>Annota quando il flusso cala, senza riprodurre il guasto.</p>
      </div>
    </article>
    <article class="card">
      <div class="ph code"><span>CODICE</span><span class="n">3</span></div>
      <div class="body">
        <div class="lead">Codice o spia</div>
        <h4>Al momento dell'arresto</h4>
        <p>Registra sigla, orario e segnale prima di un riavvio.</p>
      </div>
    </article>
  </div>

  <div class="sect"><span class="sq">__BOLT__</span><h3>C &middot; Se osservi &rarr; verifica successiva</h3></div>
  <div class="tablebox">
    <table>
      <thead><tr><th>Se osservi</th><th>Verifica successiva</th></tr></thead>
      <tbody>
        <tr><td>Ingresso o uscita ostruiti</td><td>Documenta l'ostacolo. Ripristina gli spazi prescritti se puoi farlo in sicurezza.</td></tr>
        <tr><td>Il flusso cala prima dello stop</td><td>Confronta la sequenza con la procedura del modello. Una ventola ferma dopo lo stop non prova un guasto.</td></tr>
        <tr><td>Resta un codice o una spia</td><td>Usa il segnale esatto e il manuale del modello. Non ordinare un pezzo a partire dal solo allarme.</td></tr>
      </tbody>
    </table>
  </div>

  <div class="checks">
    <section class="panel green">
      <h4><span class="ico" style="background:#17945a;color:#fff">__CHECK__</span>Da raccogliere prima di decidere</h4>
      <ul>
        <li>__CHECK__<span>Ora dell'arresto e temperatura esterna.</span></li>
        <li>__CHECK__<span>Durata del funzionamento prima dello stop.</span></li>
        <li>__CHECK__<span>Codice o spia, fotografati senza riavviare.</span></li>
        <li>__CHECK__<span>Spazi reali attorno all'unità esterna.</span></li>
      </ul>
    </section>
    <section class="panel">
      <h4><span class="ico navy">__ALERT__</span>Il limite della tavola</h4>
      <p>Un arresto di protezione non indica da solo quale componente sia in causa. Se il comportamento si ripete, serve la procedura del modello.</p>
      <p class="hint">Riferimento di struttura: mappa 01 approvata. Dati di modello: manuale del costruttore.</p>
    </section>
  </div>

  <div class="warn">
    <div class="badge">__ALERT__Prima del ricambio</div>
    <p>Una protezione intervenuta non identifica il guasto. Non aprire i pannelli e non ripetere l'arresto per verificarlo.</p>
  </div>

  <div class="foot">
    <span>Aura Assist &middot; Mappa generica 01</span>
    <span>Stile: riferimento visivo inverter, disegni e testi originali</span>
    <span>Demo di stile, non ancora integrata nei 15 percorsi</span>
  </div>

</div>
</body>
</html>
"""

html = (HTML
        .replace("__CUT__", IMG_CUTAWAY)
        .replace("__COIL__", IMG_COIL)
        .replace("__FAN__", IMG_FAN)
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

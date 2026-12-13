"""Genera le tavole in stile poster da file JSON + indice offline.

Input:  Sviluppo-percorsi/stile-inverter/mappe/*.json
Output: Prototipo/mappe-stile/NN.html, index.html
Immagini e font stanno in Prototipo/mappe-stile/img e /fonts (separati dal HTML).

Uso: python genera_mappe.py
"""
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).resolve().parent / "mappe"
OUT = ROOT / "Prototipo" / "mappe-stile"

ICONS = {
    "book": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H11v16H6.5A2.5 2.5 0 0 0 4 21.5zM20 5.5A2.5 2.5 0 0 0 17.5 3H13v16h4.5A2.5 2.5 0 0 1 20 21.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',
    "bulb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.5.4.8 1 .8 1.6V17h5.4v-1.5c0-.6.3-1.2.8-1.6A6 6 0 0 0 12 3z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "gear": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.8v2.4M12 18.8v2.4M3.6 12H6M18 12h2.4M6.1 6.1l1.7 1.7M16.2 16.2l1.7 1.7M17.9 6.1l-1.7 1.7M7.8 16.2l-1.7 1.7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M15 15l5 5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg>',
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "alert": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5l9 16H3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M12 9.5v4.2M12 16.6v.2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    "table": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="4.5" width="17" height="15" rx="2" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M3.5 9.5h17M9.5 9.5v10" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>',
    "bolt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2.5L5.5 13.5H11l-1 8 8-11.5h-5.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',
}

CSS = """
  @font-face{font-family:"Inter";src:url("fonts/inter.woff2") format("woff2");
             font-weight:100 900;font-style:normal;font-display:swap}
  :root{
    --navy:#0b2135; --bar-a:#0d2a45; --bar-b:#1c628f; --ice:#eef6fa;
    --line:#d3e2ec; --ink:#12314a; --muted:#4a657a; --azure:#2f8fbf;
    --yellow:#f5c518; --yellow-bg:#fff8dd; --yellow-line:#e9bf37;
    --green:#17945a; --green-bg:#eefaf3; --green-line:#b7e3c9;
    --shadow:0 8px 24px rgba(11,33,53,.07);
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--ice);color:var(--ink);
       font-family:"Inter","Segoe UI",system-ui,-apple-system,sans-serif;
       font-size:16px;line-height:1.5;-webkit-font-smoothing:antialiased}
  h1,h2,h3,h4{margin:0;font-weight:800;letter-spacing:-.015em;color:var(--navy);line-height:1.1}
  p{margin:0} a{color:#1f6f99}
  .wrap{max-width:1180px;margin:0 auto;padding:0 18px 56px}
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
  .kicker{margin-bottom:8px;font-size:12px;font-weight:800;letter-spacing:.12em;
          text-transform:uppercase;color:#1f6f99}
  .intro-p{margin-top:10px;max-width:70ch;font-size:15px;color:#33526b}
  .intro{display:grid;grid-template-columns:1.1fr 1.4fr 1fr;gap:14px;margin-top:22px;align-items:stretch}
  .panel{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 17px;
         box-shadow:var(--shadow);display:flex;flex-direction:column}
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
  .yellow .ico{background:var(--yellow)}
  b,strong{color:var(--navy)}
  .sect{display:flex;align-items:center;gap:12px;margin:30px 0 12px;color:#fff;
        background:linear-gradient(100deg,var(--bar-a),var(--bar-b));
        border-radius:12px;padding:10px 14px;box-shadow:0 4px 14px rgba(11,33,53,.18)}
  .sect .sq{width:44px;height:44px;border-radius:11px;background:rgba(255,255,255,.15);
            display:grid;place-items:center;flex:0 0 auto}
  .sect .sq svg{width:22px;height:22px;color:#fff}
  .sect h3{color:#fff;font-size:clamp(15px,2vw,19px);letter-spacing:-.01em}
  .stage{position:relative;background:linear-gradient(180deg,#ffffff,#f0f8fc);border:1px solid var(--line);
         border-radius:18px;padding:10px;box-shadow:var(--shadow)}
  .stage img{width:100%;display:block;border-radius:12px}
  .leaders{position:absolute;inset:10px;width:calc(100% - 20px);height:calc(100% - 20px);pointer-events:none}
  .leader{stroke:#d9a916;stroke-width:2.4;fill:none}
  .dot{fill:var(--yellow);stroke:#0b2135;stroke-width:2}
  .chip{position:absolute;background:var(--yellow-bg);border:1.6px solid var(--yellow-line);border-radius:10px;
        padding:7px 10px;max-width:190px;box-shadow:0 3px 10px rgba(11,33,53,.12)}
  .chip .k{display:flex;align-items:center;gap:6px;font-size:13.5px;font-weight:800;color:var(--navy);line-height:1.25}
  .chip .k i{width:18px;height:18px;border-radius:50%;background:var(--navy);color:#fff;font-style:normal;
             font-size:11px;display:grid;place-items:center;font-weight:800}
  .chip .d{font-size:12px;color:#3f5c72;margin-top:2px}
  .cap{font-size:12.5px;color:var(--muted);margin:9px 2px 0}
  .pins{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;
        clip-path:inset(50%);white-space:nowrap;border:0}
  .compare{display:grid;grid-template-columns:1fr 1fr;gap:14px}
  .view{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px;box-shadow:var(--shadow)}
  .view h4{font-size:15px;margin-bottom:6px}
  .view svg{width:100%;height:auto;display:block}
  .view p{font-size:13px;color:var(--muted);margin-top:6px}
  .note{font-size:12.5px;color:var(--muted);margin-top:10px;background:#eaf4f9;border-radius:10px;padding:9px 12px}
  .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
  .card{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:var(--shadow);
        display:flex;flex-direction:column}
  .card .ph{position:relative;aspect-ratio:3/2;background:#eaf4f9;overflow:hidden}
  .card .ph img{width:100%;height:100%;object-fit:cover;object-position:50% 42%;display:block}
  .card .ph.tall img{object-position:50% 58%}
  .card .ph .n{position:absolute;left:9px;top:9px;width:34px;height:34px;border-radius:50%;background:var(--navy);
               color:#fff;font-size:14px;font-weight:800;display:grid;place-items:center;border:2px solid #fff}
  .card .body{padding:12px 13px 14px}
  .card h4{font-size:15.5px;margin-bottom:3px}
  .card .lead{font-size:12px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;
              color:var(--azure);margin-bottom:5px}
  .card p{font-size:13.5px;color:#3f5c72}
  .card .code{display:grid;place-items:center;height:100%;background:linear-gradient(180deg,#123a58,#0b2135)}
  .card .code span{background:#0f2c44;border:2px solid #3d7597;border-radius:8px;color:#8fe3c6;
                   font-family:ui-monospace,Consolas,monospace;font-size:15px;letter-spacing:.16em;padding:7px 14px}
  .tablebox{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:var(--shadow)}
  table{width:100%;border-collapse:collapse;font-size:14px}
  thead th{background:#0f3352;color:#fff;text-align:left;padding:11px 14px;font-size:12.5px;
           letter-spacing:.08em;text-transform:uppercase}
  tbody td{padding:11px 14px;border-top:1px solid var(--line);vertical-align:top}
  tbody tr:nth-child(even){background:#f4fafd}
  tbody td:first-child{width:38%;font-weight:700;color:var(--navy)}
  tbody td:last-child{color:#3f5c72}
  .checks{display:grid;grid-template-columns:1.25fr 1fr;gap:14px;margin-top:14px}
  .green{background:var(--green-bg);border:1.5px solid var(--green-line)}
  .green ul{list-style:none;margin:6px 0 0;padding:0}
  .green li{display:flex;gap:9px;align-items:flex-start;font-size:13.8px;color:#20463a;margin-top:8px}
  .green li svg{width:17px;height:17px;color:var(--green);flex:0 0 auto;margin-top:2px}
  .warn{display:flex;gap:14px;align-items:center;margin-top:20px;background:var(--yellow-bg);
        border:1.8px solid var(--yellow-line);border-radius:14px;padding:12px 14px}
  .warn .badge{display:flex;align-items:center;gap:8px;font-weight:900;color:var(--navy);
               text-transform:uppercase;letter-spacing:.03em;font-size:14px;white-space:nowrap}
  .warn .badge svg{width:21px;height:21px;color:#b07d00}
  .warn p{font-size:13.5px;color:#3f4a53;border-left:1.5px solid var(--yellow-line);padding-left:14px}
  .foot{margin-top:18px;font-size:12.5px;color:var(--muted);display:flex;flex-wrap:wrap;gap:6px 18px}
  .back{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-weight:700;font-size:14px;
        text-decoration:none;color:#1f6f99;margin-top:8px}
  /* indice */
  .idx{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:14px;margin-top:18px}
  .idx a{display:block;text-decoration:none;background:#fff;border:1px solid var(--line);border-radius:16px;
         padding:14px 16px;box-shadow:var(--shadow);color:var(--ink);min-height:104px}
  .idx a:hover{border-color:#8fc3dd}
  .idx .n{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#1f6f99}
  .idx h3{font-size:17px;margin:6px 0 4px;letter-spacing:-.01em}
  .idx .a{font-size:12.5px;color:var(--muted)}
  .find{display:flex;gap:10px;align-items:center;margin-top:18px}
  .find input{flex:1;min-height:48px;border:1.5px solid var(--line);border-radius:12px;padding:10px 14px;
              font:inherit;color:var(--ink);background:#fff}
  .find input:focus{outline:3px solid #b8e0f2;outline-offset:1px}
  .empty{margin-top:16px;font-size:14px;color:var(--muted)}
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
  @media (max-width:880px){
    .intro,.compare,.cards,.checks{grid-template-columns:1fr}
    .chip,.leaders{display:none}
    .pins{position:static;width:auto;height:auto;margin:10px 0 0;overflow:visible;
          clip-path:none;white-space:normal;display:flex;flex-wrap:wrap;gap:8px}
    .pins span{display:inline-flex;align-items:center;gap:6px;background:var(--yellow-bg);
               border:1.4px solid var(--yellow-line);border-radius:999px;padding:5px 10px;font-size:12.5px;
               font-weight:700;color:var(--navy)}
    .pins i{width:18px;height:18px;border-radius:50%;background:var(--navy);color:#fff;font-style:normal;
            font-size:11px;display:grid;place-items:center;font-weight:800}
    .top{border-radius:0 0 14px 14px}
    .warn{flex-direction:column;align-items:flex-start}
    .warn p{border-left:0;border-top:1.5px solid var(--yellow-line);padding:10px 0 0}
  }
"""


def esc(text: str) -> str:
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def slug(text: str) -> str:
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return norm.lower()


def head(page) -> str:
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aura Assist · Mappa {page['numero']} · {esc(page['titolo'])}</title>
<style>{CSS}</style>
</head>
<body>
<div class="top">
  <div class="top-in">
    <div class="num">{page['numero']}</div>
    <div class="brand">Aura Assist<span class="long"> · Mappa tecnica</span></div>
    <div class="tag">{esc(page['area'])}</div>
  </div>
</div>
<div class="wrap">
  <header class="masthead">
    <p class="kicker">{esc(page['kicker'])}</p>
    <h1>{esc(page['titolo'])}</h1>
    <div class="rule"></div>
    <p class="sub">{esc(page['sottotitolo'])}</p>
    <p class="intro-p">{esc(page['intro'])}</p>
  </header>

  <div class="intro">
    <section class="panel">
      <h4><span class="ico navy">{ICONS['book']}</span>Cosa descrive</h4>
      <p>{page['cosa']['testo']}</p>
      <p class="hint">{esc(page['cosa']['nota'])}</p>
    </section>
    <div class="cut"><img src="{page['spaccato']['img']}" alt="{esc(page['spaccato']['alt'])}"></div>
    <section class="panel yellow">
      <h4><span class="ico">{ICONS['bulb']}</span>Indizio chiave</h4>
      <p>{page['indizio']['testo']}</p>
      <p class="hint">{esc(page['indizio']['nota'])}</p>
    </section>
  </div>
"""


def stage(page) -> str:
    lines, chips, pins = [], [], []
    for c in page["componenti"]:
        px, py = float(c["x"]), float(c["y"])
        side = c.get("lato") or ("sx" if px < 0.5 else "dx")
        x0 = 0.20 if side == "sx" else 0.80
        elbow = px - 0.09 if side == "sx" else px + 0.09
        lines.append(
            f'<path class="leader" d="M {x0*1000:.0f} {py*1000:.0f} L {elbow*1000:.0f} {py*1000:.0f}'
            f' L {px*1000:.0f} {py*1000:.0f}"/>'
            f'<circle class="dot" cx="{px*1000:.0f}" cy="{py*1000:.0f}" r="7"/>'
        )
        top = min(max(py * 100 - 4, 4), 72)
        pos = "left:2%" if side == "sx" else "right:1.5%"
        chips.append(
            f'<div class="chip" aria-hidden="true" style="{pos};top:{top:.1f}%">'
            f'<div class="k"><i>{c["lettera"]}</i>{esc(c["nome"])}</div>'
            f'<div class="d">{esc(c["descr"])}</div></div>'
        )
        pins.append(
            f'<span role="listitem"><i aria-hidden="true">{c["lettera"]}</i>{esc(c["nome"])}</span>'
        )
    return f"""
  <div class="sect"><span class="sq">{ICONS['gear']}</span><h3>{esc(page.get('sezioneA') or 'A · Riconosci i componenti nello spaccato')}</h3></div>
  <div class="stage">
    <img src="{page['spaccato']['img']}" alt="{esc(page['spaccato']['alt'])}">
    <svg class="leaders" viewBox="0 0 1000 1000" preserveAspectRatio="none" aria-hidden="true" focusable="false">
      {''.join(lines)}
    </svg>
    {''.join(chips)}
    <div class="pins" role="list" aria-label="Componenti indicati nello spaccato">{''.join(pins)}</div>
    <p class="cap">Disposizione indicativa: non è lo schema di un costruttore.</p>
  </div>
"""


def compare(page) -> str:
    conf = page.get("confronto")
    if not conf:
        return ""
    tipo = conf.get("tipo", "aria")
    if tipo == "aria":
        svg_left = """<svg viewBox="0 0 320 120" role="img" aria-label="L'aria espulsa si allontana dall'unità">
        <rect x="118" y="34" width="84" height="52" rx="8" fill="#dceff8" stroke="#2f8fbf" stroke-width="2"/>
        <text x="160" y="65" text-anchor="middle" font-size="13" font-weight="700" fill="#123a58">UNITÀ</text>
        <path d="M14 60 H104" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round"/>
        <path d="M96 48 L112 60 L96 72" fill="none" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M216 60 H300" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round"/>
        <path d="M292 48 L306 60 L292 72" fill="none" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>"""
        svg_right = """<svg viewBox="0 0 320 120" role="img" aria-label="Parte dell'aria può tornare verso la ripresa">
        <defs><pattern id="h" width="6" height="6" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">
          <line x1="0" y1="0" x2="0" y2="6" stroke="#8aa2b3" stroke-width="2"/></pattern></defs>
        <rect x="118" y="34" width="84" height="52" rx="8" fill="#dceff8" stroke="#2f8fbf" stroke-width="2"/>
        <text x="160" y="65" text-anchor="middle" font-size="13" font-weight="700" fill="#123a58">UNITÀ</text>
        <path d="M14 60 H104" stroke="#2f8fbf" stroke-width="6" stroke-linecap="round"/>
        <path d="M216 44 H272" stroke="#b5651d" stroke-width="5" stroke-linecap="round"/>
        <path d="M266 38 L280 44 L266 50" fill="none" stroke="#b5651d" stroke-width="5" stroke-linejoin="round"/>
        <path d="M280 44 C300 20 250 8 196 16" fill="none" stroke="#b5651d" stroke-width="5" stroke-linecap="round"/>
        <path d="M206 9 L192 16 L206 23" fill="none" stroke="#b5651d" stroke-width="5" stroke-linejoin="round"/>
        <rect x="286" y="62" width="18" height="46" fill="url(#h)" stroke="#8aa2b3" stroke-width="1.5"/>
        <text x="266" y="118" text-anchor="middle" font-size="10" fill="#4a657a">ostacolo</text>
      </svg>"""
    else:  # scarico
        svg_left = """<svg viewBox="0 0 320 120" role="img" aria-label="Scarico in discesa con terminale libero">
        <rect x="16" y="18" width="70" height="34" rx="6" fill="#dceff8" stroke="#2f8fbf" stroke-width="2"/>
        <text x="51" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#123a58">SPLIT</text>
        <path d="M86 46 L150 60 L250 60" fill="none" stroke="#2f8fbf" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="262" cy="66" r="3" fill="#2f8fbf"/><circle cx="262" cy="76" r="3" fill="#2f8fbf"/>
        <path d="M120 78 H300" stroke="#b9c9d4" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 6"/>
        <text x="210" y="98" text-anchor="middle" font-size="10" fill="#4a657a">terminale libero, acqua giù</text>
      </svg>"""
        svg_right = """<svg viewBox="0 0 320 120" role="img" aria-label="Scarico con contropendenza o terminale immerso">
        <rect x="16" y="18" width="70" height="34" rx="6" fill="#dceff8" stroke="#2f8fbf" stroke-width="2"/>
        <text x="51" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#123a58">SPLIT</text>
        <path d="M86 46 L160 66 L214 46" fill="none" stroke="#b5651d" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M214 46 L214 74" fill="none" stroke="#b5651d" stroke-width="7" stroke-linecap="round"/>
        <ellipse cx="228" cy="90" rx="42" ry="10" fill="#cfe6f2" stroke="#8fb8cc" stroke-width="1.5"/>
        <text x="228" y="112" text-anchor="middle" font-size="10" fill="#4a657a">risalita o immersione</text>
      </svg>"""
    fonte = f" Riferimento: <b>{esc(conf['fonte'])}</b>." if conf.get("fonte") else ""
    return f"""
  <div class="sect"><span class="sq">{ICONS['search']}</span><h3>{esc(conf['titolo'])}</h3></div>
  <div class="compare">
    <div class="view"><h4>{esc(conf['sinistra']['titolo'])}</h4>{svg_left}<p>{esc(conf['sinistra']['testo'])}</p></div>
    <div class="view"><h4>{esc(conf['destra']['titolo'])}</h4>{svg_right}<p>{esc(conf['destra']['testo'])}</p></div>
  </div>
  <p class="note"><b>Cosa confrontare:</b> {esc(conf['nota'])}{fonte}</p>
"""


def checks(page) -> str:
    block = page.get("verifiche")
    if not block:
        return ""
    cards = []
    for v in block["voci"]:
        if v.get("display"):
            media = f'<div class="ph code"><span>{esc(v["display"])}</span><span class="n" aria-hidden="true">{v["n"]}</span></div>'
        else:
            crop = " tall" if v.get("crop") == "tall" else ""
            media = (f'<div class="ph{crop}"><img src="{v["img"]}" alt="{esc(v["alt"])}">'
                     f'<span class="n" aria-hidden="true">{v["n"]}</span></div>')
        cards.append(f"""
    <article class="card">
      {media}
      <div class="body">
        <div class="lead">{esc(v['occhiello'])}</div>
        <h4>{esc(v['titolo'])}</h4>
        <p>{esc(v['testo'])}</p>
      </div>
    </article>""")
    return f"""
  <div class="sect"><span class="sq">{ICONS['table']}</span><h3>{esc(block['titolo'])}</h3></div>
  <div class="cards">{''.join(cards)}</div>
"""


def table(page) -> str:
    tab = page.get("tabella")
    if not tab:
        return ""
    head_cells = "".join(f"<th>{esc(h)}</th>" for h in tab["intestazioni"])
    rows = "".join(
        "<tr>" + "".join(f"<td>{esc(cell)}</td>" for cell in row) + "</tr>"
        for row in tab["righe"]
    )
    return f"""
  <div class="sect"><span class="sq">{ICONS['bolt']}</span><h3>{esc(tab['titolo'])}</h3></div>
  <div class="tablebox">
    <table>
      <thead><tr>{head_cells}</tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>
"""


def tail(page) -> str:
    items = "".join(
        f'<li>{ICONS["check"]}<span>{esc(v)}</span></li>' for v in page["checklist"]["voci"]
    )
    limit = page.get("limite")
    limit_html = ""
    if limit:
        limit_html = f"""
    <section class="panel">
      <h4><span class="ico navy">{ICONS['alert']}</span>{esc(limit['titolo'])}</h4>
      <p>{esc(limit['testo'])}</p>
      <p class="hint">{esc(limit.get('nota',''))}</p>
    </section>"""
    return f"""
  <div class="checks">
    <section class="panel green">
      <h4><span class="ico" style="background:#17945a;color:#fff">{ICONS['check']}</span>{esc(page['checklist']['titolo'])}</h4>
      <ul>{items}</ul>
    </section>{limit_html}
  </div>

  <div class="warn">
    <div class="badge">{ICONS['alert']}Prima del ricambio</div>
    <p>{esc(page['avvertenza'])}</p>
  </div>

  <div class="foot">
    <span>Aura Assist · Mappa generica {page['numero']}</span>
    <span>Tavola e illustrazioni originali · stile: riferimento inverter</span>
    <a class="back" href="index.html">&larr; Tutte le mappe</a>
  </div>
</div>
</body>
</html>
"""


def build(page) -> str:
    return head(page) + stage(page) + compare(page) + checks(page) + table(page) + tail(page)


INDEX_HEAD = f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aura Assist · Mappe visive</title>
<style>{CSS}</style>
</head>
<body>
<div class="top">
  <div class="top-in">
    <div class="num">AA</div>
    <div class="brand">Aura Assist<span class="long"> · Mappe visive</span></div>
    <div class="tag">Dal sintomo alla verifica</div>
  </div>
</div>
<div class="wrap">
  <header class="masthead">
    <p class="kicker">Raccolta in stile poster tecnico</p>
    <h1>Mappe visive</h1>
    <div class="rule"></div>
    <p class="sub">Parti dal sintomo, osserva il dettaglio, scegli la verifica successiva.</p>
  </header>
  <div class="find">
    <label for="q" class="sr-only" style="position:absolute;left:-9999px">Cerca un sintomo</label>
    <input id="q" type="search" placeholder="Cerca un sintomo o una categoria" autocomplete="off">
  </div>
  <div class="idx" id="idx">
"""

INDEX_TAIL = """  </div>
  <p class="empty" id="empty" hidden>Nessun risultato: prova con un'altra parola.</p>
  <div class="foot">
    <span>Aura Assist · raccolta online e offline</span>
    <span>Mappe generiche: per misure e procedure fa fede il manuale del modello</span>
  </div>
</div>
<script>
  var q = document.getElementById('q');
  var cards = Array.prototype.slice.call(document.querySelectorAll('.idx a'));
  var empty = document.getElementById('empty');
  q.addEventListener('input', function () {
    var t = q.value.toLowerCase().trim();
    var shown = 0;
    cards.forEach(function (c) {
      var hit = !t || c.dataset.testo.indexOf(t) !== -1;
      c.style.display = hit ? '' : 'none';
      if (hit) shown++;
    });
    empty.hidden = shown > 0;
  });
</script>
</body>
</html>
"""


def build_index(pages) -> str:
    cards = []
    for p in pages:
        testo = slug(p["titolo"] + " " + p["area"] + " " + p["kicker"])
        cards.append(f"""    <a href="{p['numero']}.html" data-testo="{testo}">
      <div class="n">Mappa {p['numero']} · {esc(p['area'])}</div>
      <h3>{esc(p['titolo'])}</h3>
      <div class="a">{esc(p['sottotitolo'])}</div>
    </a>
""")
    return INDEX_HEAD + "".join(cards) + INDEX_TAIL


def main():
    files = sorted(DATA.glob("*.json"))
    if not files:
        raise SystemExit("nessun JSON in mappe/")
    pages = []
    for f in files:
        page = json.loads(f.read_text(encoding="utf-8"))
        pages.append(page)
        target = OUT / f"{page['numero']}.html"
        target.write_text(build(page), encoding="utf-8")
        print(f"{target.name}: {target.stat().st_size // 1024} KB")
    index = OUT / "index.html"
    index.write_text(build_index(pages), encoding="utf-8")
    print(f"index.html: {index.stat().st_size // 1024} KB · {len(pages)} mappe")


if __name__ == "__main__":
    main()

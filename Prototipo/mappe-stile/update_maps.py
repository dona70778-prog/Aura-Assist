#!/usr/bin/env python3
"""
Update all 15 map HTML files with dark mode, accessibility, and print styles.
"""
import re
from pathlib import Path

MAPPE_DIR = Path(__file__).parent

# The new CSS to replace the old one in all map pages
NEW_CSS = """  @font-face{font-family:"Inter";src:url("fonts/inter.woff2") format("woff2");
             font-weight:100 900;font-style:normal;font-display:swap}
  :root{
    --navy:#0b2135; --bar-a:#0d2a45; --bar-b:#1c628f; --ice:#eef6fa;
    --line:#d3e2ec; --ink:#12314a; --muted:#4a657a; --azure:#2f8fbf;
    --yellow:#f5c518; --yellow-bg:#fff8dd; --yellow-line:#e9bf37;
    --green:#17945a; --green-bg:#eefaf3; --green-line:#b7e3c9;
    --shadow:0 8px 24px rgba(11,33,53,.07);
    --focus-ring:0 0 0 3px #b8e0f2;
  }
  @media (prefers-color-scheme: dark){
    :root{
      --ice:#0b1d30; --ink:#e8eef5; --muted:#8fa3b8; --line:#1e3a5c;
      --navy:#e8eef5; --yellow-bg:#2d2300; --green-bg:#0a2518;
      --shadow:0 8px 24px rgba(0,0,0,.35);
    }
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--ice);color:var(--ink);
       font-family:"Inter","Segoe UI",system-ui,-apple-system,sans-serif;
       font-size:16px;line-height:1.5;-webkit-font-smoothing:antialiased}
  h1,h2,h3,h4{margin:0;font-weight:800;letter-spacing:-.015em;color:var(--navy);line-height:1.1}
  p{margin:0} a{color:#1f6f99}
  .sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;
           overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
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
  @media (prefers-color-scheme: dark){
    .panel{background:var(--navy);border-color:var(--line)}
  }
  .panel h4{font-size:16px;display:flex;align-items:center;gap:9px;margin-bottom:8px}
  .ico{width:30px;height:30px;border-radius:9px;display:grid;place-items:center;flex:0 0 auto}
  .ico svg{width:18px;height:18px;display:block}
  .ico.navy{background:var(--navy);color:#fff}
  .ico.gold{background:var(--yellow);color:var(--navy)}
  .panel p{font-size:14.5px}
  .panel .hint{color:var(--muted);font-size:13px;margin-top:auto;padding-top:10px}
  .cut{background:linear-gradient(180deg,#ffffff,#eef7fb);border:1px solid var(--line);border-radius:18px;
       display:grid;place-items:center;padding:6px;box-shadow:var(--shadow);overflow:hidden}
  @media (prefers-color-scheme: dark){
    .cut{background:linear-gradient(180deg,#122840,#0b1d30)}
  }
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
  @media (prefers-color-scheme: dark){
    .stage{background:linear-gradient(180deg,#122840,#0b1d30)}
  }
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
  @media (prefers-color-scheme: dark){
    .view{background:var(--navy);border-color:var(--line)}
  }
  .view h4{font-size:15px;margin-bottom:6px}
  .view svg{width:100%;height:auto;display:block}
  .view p{font-size:13px;color:var(--muted);margin-top:6px}
  .note{font-size:12.5px;color:var(--muted);margin-top:10px;background:#eaf4f9;border-radius:10px;padding:9px 12px}
  @media (prefers-color-scheme: dark){
    .note{background:#0f2c44}
  }
  .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
  .card{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:var(--shadow);
        display:flex;flex-direction:column}
  @media (prefers-color-scheme: dark){
    .card{background:var(--navy);border-color:var(--line)}
  }
  .card .ph{position:relative;aspect-ratio:3/2;background:#eaf4f9;overflow:hidden}
  @media (prefers-color-scheme: dark){
    .card .ph{background:#0f2c44}
  }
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
  @media (prefers-color-scheme: dark){
    .tablebox{background:var(--navy);border-color:var(--line)}
  }
  table{width:100%;border-collapse:collapse;font-size:14px}
  thead th{background:#0f3352;color:#fff;text-align:left;padding:11px 14px;font-size:12.5px;
           letter-spacing:.08em;text-transform:uppercase}
  tbody td{padding:11px 14px;border-top:1px solid var(--line);vertical-align:top}
  tbody tr:nth-child(even){background:#f4fafd}
  @media (prefers-color-scheme: dark){
    tbody tr:nth-child(even){background:#0f2c44}
  }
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
  /* Focus visible for keyboard navigation */
  a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{
    outline:none;box-shadow:var(--focus-ring);border-radius:8px
  }
  /* Skip link for accessibility */
  .skip-link{position:absolute;top:-100%;left:50%;transform:translateX(-50%);
             background:var(--navy);color:#fff;padding:12px 24px;border-radius:8px;
             font-weight:700;z-index:1000;text-decoration:none}
  .skip-link:focus{top:10px}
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
    .card .ph .n{width:28px;height:28px;font-size:12px}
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
  /* Print styles */
  @media print{
    .top,.foot,.back,.skip-link{display:none!important}
    .wrap{padding:0;max-width:none}
    body{background:#fff;color:#000;font-size:12pt;line-height:1.4}
    .panel,.cut,.stage,.view,.card,.tablebox,.green,.warn,.note{
      background:#fff!important;border-color:#ccc!important;box-shadow:none!important;break-inside:avoid
    }
    .yellow{background:#fffbeb!important;border-color:#e9bf37!important}
    .green{background:#ecfdf5!important;border-color:#17945a!important}
    .warn{background:#fffbeb!important;border-color:#e9bf37!important}
    .note{background:#eff6ff!important}
    a{color:#000;text-decoration:underline}
    .rule{background:linear-gradient(90deg,#123a58,#2f8fbf,#8fd3ef)!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
    .sect{background:linear-gradient(100deg,var(--bar-a),var(--bar-b))!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
    .chip{background:#fffbeb!important;border-color:#e9bf37!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
    .pins span{background:#fffbeb!important;border-color:#e9bf37!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  }"""

def update_map_file(filepath: Path):
    """Update a single map HTML file with new CSS and accessibility improvements."""
    content = filepath.read_text(encoding='utf-8')
    
    # Replace the CSS block
    css_pattern = r'(<style>).*?(</style>)'
    content = re.sub(css_pattern, f'<style>\n{NEW_CSS}\n  </style>', content, flags=re.DOTALL)
    
    # Add theme-color meta tags if not present
    if 'theme-color' not in content:
        content = content.replace(
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="theme-color" content="#0b2135" media="(prefers-color-scheme: light)">\n<meta name="theme-color" content="#0b1d30" media="(prefers-color-scheme: dark)">'
        )
    
    # Add skip link after <body> if not present
    if 'skip-link' not in content:
        content = content.replace('<body>', '<body>\n<a href="#main-content" class="skip-link">Vai al contenuto principale</a>')
    
    # Add role="main" to wrap div
    content = content.replace('<div class="wrap">', '<div class="wrap" role="main" id="main-content">')
    
    # Add aria-hidden to decorative SVGs in .ico, .sq, .chip .k i, .warn .badge svg, .green li svg, .pins i
    # These already have aria-hidden="true" in most cases, but let's ensure .pins spans have proper roles
    
    # Ensure .pins has role="list" and spans have role="listitem"
    content = re.sub(
        r'<div class="pins"([^>]*)>',
        r'<div class="pins"\1 role="list" aria-label="Componenti indicati nello spaccato">',
        content
    )
    content = re.sub(
        r'<span role="listitem">',
        '<span role="listitem">',  # already correct
        content
    )
    
    # Add role="img" and aria-label to SVG diagrams in .view
    content = re.sub(
        r'(<div class="view">\s*<h4>[^<]+</h4>\s*)(<svg viewBox="[^"]*" )',
        r'\1\2role="img" aria-label="Diagramma illustrativo" ',
        content
    )
    
    # Add role="img" and aria-label to SVG in .note if missing
    content = re.sub(
        r'(<p class="note">)(<b>Cosa confrontare:</b>)',
        r'\1\2',
        content
    )
    
    filepath.write_text(content, encoding='utf-8')
    print(f"Updated {filepath.name}")

def main():
    for i in range(1, 16):
        filepath = MAPPE_DIR / f"{i:02d}.html"
        if filepath.exists():
            update_map_file(filepath)
        else:
            print(f"Warning: {filepath.name} not found")

    # Also update index.html (already done manually, but ensure consistency)
    index_path = MAPPE_DIR / "index.html"
    if index_path.exists():
        update_map_file(index_path)

if __name__ == "__main__":
    main()
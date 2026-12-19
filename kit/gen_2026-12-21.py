"""Week of 21 - 27 Dec 2026: posters 21-24.
21 Monitor Stand 2.0 Desk Shelf (bestseller) · 22 Modular Metal Shelf 7 Tier (small space)
23 Baby Crib Built-in Bed (kids range) · 24 Dual Side Built-in Desk (room setup: two people)."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LOGO = open('logo.svg', encoding='utf-8').read()
BASE = """
@font-face{font-family:J;src:url(jak.woff2) format('woff2');font-weight:200 800}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:J,sans-serif}
:root{--ink:#141110;--cream:#f4efe8;--red:#d6332a;--mute:#6b625b}
body{background:var(--cream);color:var(--ink)}
.wrap{position:relative;width:1080px;height:1350px;overflow:hidden}
.logo svg{height:40px;width:auto;display:block}
.logo.w svg *{fill:#fff}
.logo.k svg *{fill:var(--ink)}
.pill{display:inline-block;font-size:21px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;padding:10px 20px;border-radius:999px}
.url{font-size:24px;font-weight:700}
.top{position:absolute;top:56px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center}
"""
def doc(css, body):
    return ('<!doctype html><html><head><meta charset="utf-8"><style>' + BASE + css +
            '</style></head><body><div class="wrap">' + body + '</div></body></html>')

CREAM = """
.ph{position:absolute;left:0;right:0;top:0;height:940px;background:url(%s) %s/cover}
.ph::before{content:"";position:absolute;left:0;right:0;top:0;height:150px;background:linear-gradient(180deg,rgba(244,239,232,.85),rgba(244,239,232,0))}
.ph::after{content:"";position:absolute;left:0;right:0;bottom:0;height:170px;background:linear-gradient(180deg,rgba(244,239,232,0),var(--cream))}
.top .pill{background:var(--red);color:#fff}
.txt{position:absolute;left:64px;right:64px;bottom:60px}
.n{font-size:30px;font-weight:800;color:var(--red);letter-spacing:.02em}
h1{font-size:96px;font-weight:800;line-height:.95;letter-spacing:-.035em;margin-top:8px}
h1 span{color:var(--mute)}
.row{display:flex;justify-content:space-between;align-items:flex-end;margin-top:30px;padding-top:26px;border-top:2px solid rgba(20,17,16,.12)}
.feat{display:flex;gap:10px;flex-wrap:nowrap}
.feat span{font-size:21px;font-weight:700;padding:10px 14px;border-radius:12px;background:#fff;white-space:nowrap}
.cta{font-size:28px;font-weight:800;background:var(--ink);color:#fff;padding:16px 26px;border-radius:999px;white-space:nowrap}
.badge{position:absolute;right:64px;top:700px;width:230px;height:230px;border-radius:50%%;background:var(--ink);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(-8deg);box-shadow:0 18px 40px rgba(0,0,0,.25)}
.badge b{font-size:64px;font-weight:800;letter-spacing:-.04em;line-height:1}
.badge small{font-size:20px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;margin-top:6px;color:rgba(255,255,255,.8)}
"""
def cream(img, pos, pill, name, h1, feats, badge=''):
    return doc(CREAM % (img, pos), f"""
<div class="ph"></div>
<div class="top"><div class="logo k">{LOGO}</div><div class="pill">{pill}</div></div>
{badge}
<div class="txt">
 <div class="n">{name}</div>
 <h1>{h1}</h1>
 <div class="row">
  <div class="feat">{''.join(f'<span>{f}</span>' for f in feats)}</div>
  <div class="cta">openwood.pk</div>
 </div>
</div>""")

posts = {}
posts['21-bestseller-monitor-stand-2'] = cream(
    'products/monitor-stand-desk-shelf/07.jpg', '50% 45%', 'Bestseller', 'Monitor Stand 2.0 Desk Shelf',
    'Screen up.<br><span>Clutter gone.</span>',
    ['Eye-level screen', '6 sizes', 'Black or white'],
    '<div class="badge"><b>500+</b><small>sold</small></div>')

posts['22-small-space-modular-metal-shelf'] = cream(
    'products/modular-metal-shelf-7-tier/01.png', '50% 30%', 'Small space', 'Modular Metal Shelf',
    'Short on space?<br><span>Build upward.</span>',
    ['Modular &amp; expandable', 'Powder-coated', 'Black or white'])

posts['23-kids-baby-crib-built-in-bed'] = cream(
    'products/baby-crib-built-in-bed/01.png', '50% 50%', 'Kids range', 'Baby Crib Built-in Bed',
    'Cosy crib.<br><span>No screws, no tools.</span>',
    ['Slots together by hand', '2 sizes'])

posts['24-room-setup-dual-side-built-in-desk'] = cream(
    'products/dual-side-built-in-desk/02.png', '50% 40%', 'Room setup', 'Dual Side Built-in Desk',
    'One desk.<br><span>Two workspaces.</span>',
    ['Seats two', 'No tools needed', 'Black or white'])

os.makedirs('out', exist_ok=True)
for k, v in posts.items():
    open(f'out/{k}.html', 'w', encoding='utf-8').write(v.replace('url(products', 'url(../products').replace('url(reviews', 'url(../reviews').replace('url(jak', 'url(../jak'))
print('\n'.join(posts))

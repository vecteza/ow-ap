"""Week of 14 - 20 Dec 2026: posters 17-20.
17 Notebook Stand (bestseller) · 18 Under Desk Cable Tray (customer review, Waqar)
19 Kids Modular Bed (kids range) · 20 XL Built-In Desk (room setup)."""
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
posts['17-bestseller-notebook-stand'] = cream(
    'products/openwood-notebook-stand/01.png', '50% 40%', 'Bestseller', 'Notebook Stand',
    'Lift your laptop.<br><span>Save your neck.</span>',
    ['No tools needed', 'Ready in 30 sec', 'Fits all laptops'],
    '<div class="badge"><b>1,600+</b><small>sold</small></div>')

posts['18-review-cable-tray'] = doc("""
body{background:var(--ink);color:var(--cream)}
.ph{position:absolute;left:0;right:0;top:0;height:900px;background:url(products/under-desk-cable-management-tray/04.png) 50% 55%/cover no-repeat}
.ph::before{content:"";position:absolute;left:0;right:0;top:0;height:190px;background:linear-gradient(180deg,rgba(20,17,16,.7),rgba(20,17,16,0))}
.ph::after{content:"";position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(180deg,rgba(20,17,16,0),var(--ink))}
.top .pill{border:2px solid rgba(255,255,255,.75);color:#fff}
.q{position:absolute;left:64px;right:64px;bottom:64px}
.stars{font-size:42px;letter-spacing:6px;color:#f5b301}
blockquote{margin-top:18px;font-size:54px;font-weight:700;line-height:1.16;letter-spacing:-.015em;color:#fff}
blockquote em{font-style:normal;color:var(--red)}
.by{margin-top:30px;padding-top:26px;border-top:2px solid rgba(244,239,232,.16);display:flex;justify-content:space-between;align-items:center;font-size:24px;font-weight:600;color:rgba(244,239,232,.7)}
.by b{color:#fff}
.by .url{color:#fff}
.cp{position:absolute;right:52px;top:470px;width:668px;height:340px}
.cp i{position:absolute;top:36px;width:208px;height:278px;border:7px solid #fff;border-radius:16px;box-shadow:0 18px 40px rgba(0,0,0,.45);background-repeat:no-repeat;background-size:cover}
.cp .a{left:0;transform:rotate(-3deg);background-image:url(reviews/under-desk-cable-management-tray/architectwaqar92-01.jpeg);background-position:40% 50%}
.cp .b{left:228px;top:24px;transform:rotate(2deg);background-image:url(reviews/under-desk-cable-management-tray/architectwaqar92-03.jpeg);background-position:50% 50%}
.cp .c{left:456px;transform:rotate(-2deg);background-image:url(reviews/under-desk-cable-management-tray/architectwaqar92-04.jpeg);background-position:60% 50%}
.cp span{position:absolute;right:0;top:-22px;font-size:19px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;background:var(--red);color:#fff;padding:9px 16px;border-radius:999px;z-index:2}
""", f"""
<div class="ph"></div>
<div class="top"><div class="logo w">{LOGO}</div><div class="pill">Customer love</div></div>
<div class="cp"><span>Waqar&rsquo;s photos</span><i class="a"></i><i class="b"></i><i class="c"></i></div>
<div class="q">
 <div class="stars">★★★★★</div>
 <blockquote>&ldquo;It exceeded all my expectations in terms of both <em>material quality and finishing</em>.&rdquo;</blockquote>
 <div class="by"><span><b>Waqar</b> &middot; Verified buyer &middot; Under Desk Cable Tray</span><span class="url">openwood.pk</span></div>
</div>""")

posts['19-kids-modular-bed'] = cream(
    'products/kids-modular-bed/01.webp', '50% 55%', 'Kids range', 'Kids Modular Bed',
    'Their own bed.<br><span>Soft, rounded edges.</span>',
    ['No tools needed', 'Fits tight spaces', '2 sizes'])

posts['20-room-setup-xl-built-in-desk'] = cream(
    'products/openwood-xl-built-in-desk/01.png', '50% 50%', 'Room setup', 'XL Built-In Desk',
    'Room for<br><span>the whole setup.</span>',
    ['Multiple monitors', 'Up to 60&Prime; wide', 'No tools needed'])

os.makedirs('out', exist_ok=True)
for k, v in posts.items():
    open(f'out/{k}.html', 'w', encoding='utf-8').write(v.replace('url(products', 'url(../products').replace('url(reviews', 'url(../reviews').replace('url(jak', 'url(../jak'))
print('\n'.join(posts))

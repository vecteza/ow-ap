"""Week of 7 - 13 Dec 2026: poster 16 (Flat Pack Desk With Storage & Cable Management, problem/solution).
Only one poster this week: the three 12.12 Sale posts (8, 9, 12 Dec) were already scheduled."""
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
posts = {}
os.makedirs('out', exist_ok=True)

posts['16-clear-desk-flat-pack-desk-storage'] = doc("""
.ph{position:absolute;left:0;right:0;top:0;height:940px;background:url(products/flat-pack-desk-with-storage-cable-management/01.png) 50% 35%/cover}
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
""", f"""
<div class="ph"></div>
<div class="top"><div class="logo k">{LOGO}</div><div class="pill">Storage built in</div></div>
<div class="txt">
 <div class="n">Flat Pack Desk With Storage &amp; Cable Management</div>
 <h1>Clear desk.<br><span>Hidden cables.</span></h1>
 <div class="row">
  <div class="feat"><span>Keeps cables tidy</span><span>Built-in storage</span><span>Ships flat-packed</span></div>
  <div class="cta">openwood.pk</div>
 </div>
</div>""")

for k, v in posts.items():
    open(f'out/{k}.html', 'w', encoding='utf-8').write(v.replace('url(out/', 'url(').replace('url(products', 'url(../products').replace('url(jak', 'url(../jak'))
print('\n'.join(posts))

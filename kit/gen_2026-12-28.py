"""Week of 28 Dec 2026 - 4 Jan 2027: posters 25-28. Four one-off layouts (no shared template).
25 Built-in Laptop Table XL (ready in 30 seconds) · 26 Harmony Desk (New Year, 2027)
27 Round Coffee Table (chai / homework) · 28 Modular 2 Tier Book Shelf (your desk has an upstairs).
Usage: python3 gen_2026-12-28.py  -> html/*.html, then screenshot at 1080x1350."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LOGO = open('logo.svg', encoding='utf-8').read()
BASE = """
@font-face{font-family:J;src:url(../jak.woff2) format('woff2');font-weight:200 800}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:J,sans-serif}
:root{--ink:#141110;--cream:#f4efe8;--red:#d6332a;--mute:#6b625b}
.w{position:relative;width:1080px;height:1350px;overflow:hidden}
.w>*{position:absolute}
.logo svg{height:44px;width:auto;display:block}
.logo.l svg *{fill:#fff}.logo.k svg *{fill:var(--ink)}
.url{font-size:28px;font-weight:700}
"""
def doc(css, body):
    return ('<!doctype html><html><head><meta charset="utf-8"><style>' + BASE + css +
            '</style></head><body><div class="w">' + body + '</div></body></html>')
P = {}

P['25-ready-in-30-laptop-table-xl'] = doc("""
.w{background:var(--red);color:var(--cream)}
.logo{left:64px;top:60px}.url{right:64px;top:66px}
.num{left:0;right:0;top:96px;text-align:center;font-size:680px;font-weight:800;line-height:.95;letter-spacing:-.07em;text-indent:-.05em}
.sh{left:170px;top:985px;width:700px;height:100px;border-radius:50%;background:rgba(60,8,4,.55);filter:blur(38px);transform:rotate(-9deg)}
.pr{left:150px;top:432px;width:790px}
h1{left:64px;bottom:60px;font-size:76px;font-weight:800;line-height:.98;letter-spacing:-.04em}
.n{right:64px;bottom:66px;text-align:right;font-size:28px;font-weight:700;line-height:1.35}
""", f"""
<div class="num">30</div><div class="sh"></div><img class="pr" src="../cut/laptop-table-xl.png">
<div class="logo l">{LOGO}</div><div class="url">openwood.pk</div>
<h1>seconds to set up.<br>Zero tools.</h1>
<div class="n">Built-in Laptop<br>Table XL</div>""")

# photo is 1080 square placed at y=270; the wall is extended upward from its own top rows
MON = "polygon(%s)" % ",".join(f"{x*1080/1024:.1f}px {y*1080/1024:.1f}px" for x, y in ((339,121),(672,120),(672,312),(339,312)))
P['26-new-year-harmony-desk'] = doc("""
.w{background:#141110;color:var(--cream)}
.ext{left:0;top:0;width:1080px;height:330px;overflow:hidden}
.ext img{width:1080px;height:330px;display:block}
.ph{left:0;top:270px;width:1080px;height:1080px;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 40px)}
.mon{left:0;top:270px;width:1080px;height:1080px;clip-path:""" + MON + """}
.sd{inset:0;background:linear-gradient(180deg,rgba(20,17,16,.42) 0,rgba(20,17,16,.12) 34%,rgba(20,17,16,0) 60%,rgba(20,17,16,.72) 100%)}
.logo{left:64px;top:56px}.url{right:64px;top:62px}
.num{left:0;right:0;top:112px;text-align:center;font-size:404px;font-weight:800;line-height:.86;letter-spacing:-.05em;text-indent:-.05em}
.s{left:738px;top:458px;font-size:50px;font-weight:800;line-height:1.02;letter-spacing:-.03em}
.a{left:64px;bottom:56px;font-size:36px;font-weight:800;line-height:1.1;letter-spacing:-.02em}
.b{right:64px;bottom:56px;text-align:right;font-size:28px;font-weight:600;line-height:1.35}
""", f"""
<div class="ext"><img src="../cut/harmony-top.jpg"></div>
<img class="ph" src="../products/harmony-desk/08.png"><div class="sd"></div>
<div class="num">2027</div><img class="mon" src="../products/harmony-desk/08.png">
<div class="logo l">{LOGO}</div><div class="url">openwood.pk</div>
<div class="s">starts at<br>this desk.</div>
<div class="a">Harmony<br>Desk</div><div class="b">3 sizes<br>Black or white</div>""")

P['27-chai-homework-round-coffee-table'] = doc("""
.w{background:var(--cream);color:var(--ink)}
.c{border-radius:50%;background-repeat:no-repeat}
.c1{left:400px;top:70px;width:760px;height:760px;background-image:url(../products/multipurpose-round-table/07.png);background-size:840px;background-position:-36px -70px}
.c2{left:-90px;top:600px;width:740px;height:740px;background-image:url(../products/multipurpose-round-table/08.png);background-size:840px;background-position:-6px -100px;border:14px solid var(--cream);background-origin:border-box}
.logo{left:64px;top:60px}
.t{font-weight:800;font-size:118px;line-height:.9;letter-spacing:-.05em}
.t1{left:64px;top:300px}.t2{left:676px;top:908px;font-size:68px;white-space:nowrap}
.t span{color:var(--red)}
.n{left:678px;top:1070px;font-size:30px;font-weight:700;line-height:1.35;color:var(--mute)}
.url{right:64px;bottom:60px}
""", f"""
<div class="c c1"></div><div class="c c2"></div>
<div class="logo k">{LOGO}</div>
<div class="t t1">Chai<br>at <span>5.</span></div>
<div class="t t2">Homework<br>at <span>6.</span></div>
<div class="n">Round Coffee Table<br>2 sizes, black or white</div>
<div class="url">openwood.pk</div>""")

P['28-upstairs-2-tier-book-shelf'] = doc("""
.w{background:#3a261b;color:var(--cream)}
.ph{left:0;top:392px;width:1080px;height:958px;background:url(../cut/book-shelf-03-clean.png) -70px -150px/1200px no-repeat}
.logo{left:64px;top:60px}.url{right:64px;top:66px}
h1{left:60px;top:136px;font-size:112px;font-weight:800;line-height:.93;letter-spacing:-.045em}
h1 span{color:#f0b27a}
.tag{font-size:28px;font-weight:800;color:var(--ink);background:var(--cream);padding:12px 20px;border-radius:10px}
.tag::before{content:"";position:absolute;left:-52px;top:50%;width:52px;height:4px;margin-top:-2px;background:var(--cream)}
.g1{left:846px;top:660px}.g2{left:846px;top:960px}
.f{left:0;right:0;bottom:0;height:190px;background:linear-gradient(180deg,rgba(35,22,15,0),rgba(35,22,15,.88))}
.n{left:64px;right:64px;bottom:52px;display:flex;justify-content:space-between;font-size:30px;font-weight:700}
""", f"""
<div class="ph"></div><div class="f"></div>
<div class="logo l">{LOGO}</div><div class="url">openwood.pk</div>
<h1>Your desk has<br><span>an upstairs.</span></h1>
<div class="tag g1">Upstairs</div><div class="tag g2">Downstairs</div>
<div class="n"><span>2 Tier Book Shelf</span><span>Wood, black or white</span></div>""")

os.makedirs('html', exist_ok=True)
for k, v in P.items():
    open(f'html/{k}.html', 'w', encoding='utf-8').write(v)

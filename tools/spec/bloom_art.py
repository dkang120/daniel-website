"""Finished campaign pieces for Pour Decisions, drawn in HTML around Bloom's own can photos (tools/spec/bloom-src) and
shot to images/bloom/*.webp. Run: python3 tools/spec/bloom_art.py [name ...]   then bloom.py and deck.py."""
import io, os, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parents[2]; SRC = 'tools/spec/bloom-src/'; OUT = R/'images/bloom'; OUT.mkdir(exist_ok=True)
# tonal set per flavor: back wall light, back wall dark, floor light, floor dark
SET = {'st':('#ff8fb4','#e8123f','#ffb3c8','#f0476c'),'rl':('#ff86c0','#e5127f','#ffb6d9','#ee4a9d'),'co':('#ffb257','#ee5a0c','#ffc987','#f3802d'),'sc':('#ffc4d2','#ee6a8b','#ffdbe3','#f394ab'),'wl':('#c8f06a','#3fa31f','#d9f59a','#74c43c'),'gr':('#2f7a45','#0c3a1d','#3c8a53','#17502b')}
def can(k, x, y, h, r=0, wet=True, floor=True, z=2, extra=''):
    """can standing at x (center) with its base at y, h tall"""
    w = h*697/1354; s = f'{SRC}{k}{"-wet" if wet else ""}.webp'
    a = f'<div class="can" style="left:{x-w/2:.0f}px;top:{y-h:.0f}px;width:{w:.0f}px;height:{h:.0f}px;z-index:{z};rotate:{r}deg;{extra}">'
    if floor and not r: a += f'<i class="sh" style="height:{h*.09:.0f}px;bottom:{-h*.035:.0f}px"></i><img class="rf" src="{s}">'
    return a+f'<img src="{s}"></div>'
def room(k, hz=74, lx=50):
    a,b,c,d = SET[k]
    return f'<div class="wall" style="bottom:{100-hz}%;background:radial-gradient(75% 95% at {lx}% 78%,{a} 0,{b} 100%)"></div><div class="floor" style="top:{hz}%;background:radial-gradient(70% 130% at {lx}% 0,{c} 0,{d} 100%)"></div>'
def bub(seed, n, w, h, big=54):
    import random; q = random.Random(seed); o = ''
    for _ in range(n):
        s = 7+q.random()**3*big; o += f'<i class="b" style="left:{q.uniform(0,w):.0f}px;top:{q.uniform(0,h):.0f}px;width:{s:.0f}px;height:{s:.0f}px"></i>'
    return o
def burst(t, x, y, w, bg='#0f4f2a', fg='#fff', r=-8):
    import math; p = ' '.join(f'{50+(50 if i%2 else 44.5)*math.cos(math.pi*i/14):.1f},{50+(50 if i%2 else 44.5)*math.sin(math.pi*i/14):.1f}' for i in range(28))
    return f'<div class="bu" style="left:{x}px;top:{y}px;width:{w}px;height:{w}px;color:{fg};rotate:{r}deg;font-size:{w*.1:.0f}px"><svg viewBox="0 0 100 100"><polygon points="{p}" fill="{bg}" stroke="{bg}" stroke-width="3" stroke-linejoin="round"/></svg><span>{t}</span></div>'
FACTS = '<b>3g</b>sugar'
logo = lambda x,y,w,c='#fff': f'<div class="lg" style="left:{x}px;top:{y}px;width:{w}px;height:{w*.29:.0f}px;background:{c}"></div>'

# ---- app chrome
I = {'heart':'<path d="M12 21C5 15.500 2 12 2 8a5 5 0 0 1 10-1.500A5 5 0 0 1 22 8c0 4-3 7.500-10 13z"/>','msg':'<path d="M12 3C6 3 2 6.600 2 11s4 8 9 8v3c5-2 11-6 11-11 0-4.400-4-8-10-8z"/>','save':'<path d="M5 2h14v20l-7-5-7 5z"/>','share':'<path d="M13 4l9 7-9 7v-4.500C8 13.500 4.500 15 2 19c.500-6 4-10.500 11-11z"/>'}
ic = lambda n, s, f='#fff', st='none': f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="{f}" stroke="{st}" stroke-width="1.8" stroke-linejoin="round">{I[n]}</svg>'
def tiktok(body, i, n, cap, ad=False, who='creator'):
    dots = ''.join(f'<i class="{"on" if j==i else ""}"></i>' for j in range(n))
    return f'''{body}<div class="tk"><div class="tk-g"></div><div class="tk-t"><span>Following</span><b>For You</b></div>
<div class="tk-r"><i class="av"></i>{ic("heart",66)}{ic("msg",64)}{ic("save",58)}{ic("share",64)}</div>
<div class="tk-c"><b>@{who}</b><p>{cap}</p><span class="pp">{"Sponsored" if ad else "Paid partnership"}</span>{'<div class="cta">Find it near you</div>' if ad else ''}</div>{f'<div class="tk-d">{dots}</div>' if n>1 else ''}</div>'''
nat = lambda t, y, s=66: f'<p class="nat" style="top:{y}px;font-size:{s}px"><span>{t}</span></p>'
def recipe(k, name, lines):
    rows = ''.join(f'<li>{l}</li>' for l in lines)
    return room(k,80,50)+bub(name,26,1080,1300)+f'<h2 class="rn">{name}</h2>'+can(k,352,1500,960)+f'<ul class="rc">{rows}</ul>'
A = {}
def art(name, w, h, html, q=86): A[name] = (w,h,html,q)

# ---- 1. key visual
art('kv', 2400, 1350, room('st',80,70)+bub('kv',60,2400,1000,70)+'<h1 style="font-size:326px;top:330px;left:108px">Pour<br>Decisions.</h1>'+can('st',1985,1265,1160)+burst('Dry<br>January',1130,215,290,r=9)+'<p class="ln" style="left:120px;top:985px;text-align:left;font-size:66px">Dry January, but make it fizzy.</p>'+logo(112,1130,330))
art('kv-tall', 1080, 1920, room('st',84)+bub('kt',50,1080,1500,60)+'<h1 class="c" style="font-size:214px;top:210px">Pour<br>Decisions.</h1>'+can('st',540,1700,1040)+burst('Dry<br>January',745,560,250,r=9)+'<p class="ln" style="left:0;right:0;text-align:center;bottom:64px;font-size:46px">Dry January, but make it fizzy.</p>')
# ---- 2. TikTok photo slideshows
c1 = 'five bloom pop mocktails under girls’ night budget #dryjanuary #bloompop'
S = [room('rl',78)+bub('s1',26,1080,1400)+can('sc',220,1450,800)+can('co',860,1450,800)+can('rl',360,1540,920,z=3)+can('wl',725,1540,920,z=3)+can('st',540,1640,1010,z=4)+nat('dry january mocktails for college girls on a budget',300,72),
     recipe('st','Dirty Shirley',['Bloom Pop Shirley Temple','lime','3 cherries','pebble ice']),
     recipe('rl','Raspberry Fizz',['Bloom Pop Raspberry Lemonade','frozen raspberries','mint']),
     recipe('co','Creamsicle',['Bloom Pop Classic Orange','splash of vanilla oat milk','ice']),
     room('gr',82)+bub('s5',26,1080,1400)+can('st',540,1640,1010)+can('rl',850,1580,900,z=1)+can('co',230,1580,900,z=1)+nat('save this for girls’ night. bloom pop is at walmart',330,72)]
c1 = 'girls’ night, minus the hangover. save this one #dryjanuary #bloompop'
for i,b in enumerate(S): art(f'st-{i+1}',1080,1920,tiktok(b,i,5,c1),80)
c2 = 'my after-work drink, without the bar tab #dryjanuary #bloompop'
N = [room('gr',80)+bub('n1',20,1080,1400)+can('st',540,1640,1060)+nat('3 mocktails i make instead of a $16 after-work drink',300,72),
     recipe('st','Office Shirley',['Bloom Pop Shirley Temple','lemon twist','over ice, in a coupe']),
     recipe('co','Spritz-ish',['Bloom Pop Classic Orange','soda water','orange wheel']),
     recipe('rl','Berry Mule',['Bloom Pop Raspberry Lemonade','fresh ginger','lime']),
     room('sc',80)+bub('n5',20,1080,1400)+can('rl',320,1600,960)+can('co',760,1600,960)+nat('which one are you making friday? tell me below',330,72)]
for i,b in enumerate(N): art(f'ni-{i+1}',1080,1920,tiktok(b,i,5,c2),80)
# ---- 3. Instagram carousel: one long table, cut in three
pano = '<div class="wall" style="bottom:20%;background:linear-gradient(90deg,#f0305e,#ff8fb4 22%,#f1429a 46%,#ff9fcb 55%,#f36a1c 82%,#ffb257)"></div><div class="floor" style="top:80%;background:linear-gradient(90deg,#f56a88,#ffb3c8 22%,#f576b5 46%,#ffc2de 55%,#f58b45 82%,#ffc987)"></div>'+bub('ig',90,3240,1000)
pano += '<h2 class="ih" style="left:80px;top:90px">New year,<br>same you.</h2><h2 class="ih" style="left:1160px;top:90px">Better<br>drink order.</h2><h2 class="ih" style="left:2240px;top:90px">3 to 4g sugar.<br>Zero proof.</h2>'
pano += can('st',560,1250,800)+can('rl',1080,1270,800,z=3)+can('sc',1620,1250,800)+can('wl',2160,1270,800,z=3)+can('co',2720,1250,800)
for i in range(3): art(f'ig-{i+1}',1080,1350,f'<div style="position:absolute;left:{-1080*i}px;top:0;width:3240px;height:1350px">{pano}</div>')
# ---- 4. paid
art('spark',1080,1920,tiktok(S[1],1,5,c1,ad=True),80)
art('story',1080,1920,room('st',80)+bub('sy',40,1080,1500)+f'<div class="sy"><i></i><div><em></em><b>bloomnu</b> <span>Sponsored</span></div></div><h2 class="ih" style="left:0;right:0;top:250px;text-align:center;font-size:158px">Skip the<br>$16 drink.</h2>'+can('st',540,1590,960)+burst(FACTS,770,680,230,r=8)+'<div class="shop">Shop at Walmart</div>',82)
# ---- 5. Walmart endcap
def shelf(y, ks, h, n, W=1500, x0=450):
    o = ''; st = W/n
    for i in range(n): o += can(ks[i*len(ks)//n], x0+st*(i+.5), y, h, wet=False, floor=False, extra='filter:brightness(.72) saturate(.9);translate:0 -10px;scale:.94')
    for i in range(n): o += can(ks[i*len(ks)//n], x0+st*(i+.5), y+6, h, wet=False, floor=False, z=3)
    tags = ''.join(f'<i class="tag" style="left:{W/len(ks)*(j+.5)-85:.0f}px"><b>Bloom Pop</b>{dict(st="Shirley Temple",rl="Raspberry Lemonade",co="Classic Orange",sc="Strawberry Cream",wl="Watermelon Lime")[k]}</i>' for j,k in enumerate(ks))
    return f'<div class="bay" style="left:{x0}px;width:{W}px;top:{y-h-46}px;height:{h+46}px"></div>'+o+f'<div class="lip" style="left:{x0-14}px;width:{W+28}px;top:{y+2}px">{tags}</div>'
art('walmart',2400,1350,'<div class="wall" style="bottom:0;background:linear-gradient(#e9edf1,#cdd4db)"></div><div class="floor" style="top:92%;background:linear-gradient(#aeb7c0,#d9dee3)"></div><div class="aisle l"></div><div class="aisle r"></div><div class="unit"></div>'
  +'<div class="hdr">'+room('st',100)+bub('hd',24,1560,330,40)+'<h2>Pour Decisions<br><small>start here.</small></h2>'+'</div>'+can('st',1700,418,360,r=8,z=6)+can('rl',1850,430,330,r=17,z=5)
  +shelf(728,['st','rl','co'],262,12)+shelf(1064,['sc','wl','st'],262,12)+'<div class="base"><span>Dry January, but make it fizzy.</span><img src="'+SRC+'walmart.png"></div>',86)
# ---- 6. line-up
art('lineup',2400,1350,room('gr',78)+bub('lu',60,2400,1000,60)+'<h2 class="c big">Same time Friday?</h2>'+can('sc',420,1180,720)+can('wl',1980,1180,720)+can('rl',780,1220,800,z=3)+can('co',1620,1220,800,z=3)+can('st',1200,1260,880,z=4))

CSS = '''@font-face{font-family:B;src:url(fonts/fraunces-black.woff2);font-weight:900}@font-face{font-family:T;src:url(fonts/lexend.woff2);font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}body{position:relative;overflow:hidden;font-family:T;color:#fff}.wall,.floor{position:absolute;left:0;right:0}.wall{top:0}.floor{bottom:0}
.can{position:absolute}.can img{position:absolute;inset:0;width:100%;height:100%}.can .rf{top:99.2%;transform:scaleY(-1);opacity:.42;-webkit-mask:linear-gradient(transparent 62%,#000);filter:blur(3px)}
.sh{position:absolute;left:4%;right:4%;border-radius:50%;background:rgba(90,0,30,.5);filter:blur(16px)}
.b{position:absolute;border-radius:50%;border:2.500px solid rgba(255,255,255,.7);background:radial-gradient(circle at 32% 28%,rgba(255,255,255,.75) 0 8%,rgba(255,255,255,.08) 22%)}
h1,h2{font-family:B;font-weight:900;letter-spacing:-.035em;line-height:.9}h1{position:absolute;white-space:nowrap;color:#fff6ef}.c{position:absolute;left:0;right:0;text-align:center}
.ln{position:absolute;font:600 50px/1.18 T;letter-spacing:-.03em;text-align:right;z-index:5}.lg{position:absolute;z-index:5;-webkit-mask:url(tools/spec/bloom-src/logo.svg) left center/contain no-repeat}
.bu{position:absolute;z-index:6;display:grid;place-items:center;text-align:center;font-weight:600;line-height:1.05}.bu svg{position:absolute;inset:0}.bu span{position:relative;font-family:B;font-size:1.9em;letter-spacing:-.02em;line-height:.95}.bu b{display:block;font-size:1.9em;line-height:.9}
.nat{position:absolute;left:90px;right:90px;text-align:center;font-weight:700;letter-spacing:-.03em;line-height:1.36;z-index:9}.nat span{background:#fff;color:#111;border-radius:18px;padding:6px 24px 10px;-webkit-box-decoration-break:clone}
.rn{position:absolute;left:70px;right:40px;top:178px;font-size:158px;line-height:.86;color:#fff6ef;z-index:1}
.rc{position:absolute;right:160px;left:642px;top:760px;list-style:none;z-index:8;font-weight:600;font-size:38px;line-height:1.18;letter-spacing:-.025em}.rc li{padding:20px 0;border-top:3px solid rgba(255,255,255,.75)}
.tk{position:absolute;inset:0;z-index:10}.tk-g{position:absolute;left:0;right:0;bottom:0;height:34%;background:linear-gradient(transparent,rgba(0,0,0,.55))}.tk-t{position:absolute;top:64px;left:0;right:0;display:flex;gap:44px;justify-content:center;font-size:36px;font-weight:500;opacity:.95}.tk-t span{opacity:.7}.tk-t b{font-weight:700;border-bottom:5px solid;padding-bottom:10px}
.tk-r{position:absolute;right:34px;bottom:270px;display:flex;flex-direction:column;align-items:center;gap:52px;filter:drop-shadow(0 2px 5px rgba(0,0,0,.35))}.av{width:92px;height:92px;border-radius:50%;border:4px solid #fff;background:linear-gradient(140deg,#ffd3e6,#bbe2b9)}
.tk-c{position:absolute;left:40px;right:190px;bottom:104px;font-size:33px;line-height:1.35}.tk-c b{font-weight:700;font-size:36px}.pp{display:inline-block;margin-top:14px;background:rgba(255,255,255,.24);border-radius:8px;padding:5px 14px;font-size:27px}.cta{margin-top:20px;background:#fe2c55;border-radius:12px;text-align:center;font-weight:600;font-size:36px;padding:20px}
.tk-d{position:absolute;bottom:46px;left:0;right:0;display:flex;gap:12px;justify-content:center}.tk-d i{width:14px;height:14px;border-radius:50%;background:rgba(255,255,255,.5)}.tk-d .on{background:#fff}
.ih{position:absolute;font-size:134px;color:#fff6ef;white-space:nowrap;z-index:1}
.sy{position:absolute;left:36px;right:36px;top:44px;font-size:34px;z-index:5}.sy>i{display:block;height:6px;border-radius:9px;background:linear-gradient(90deg,#fff 40%,rgba(255,255,255,.4) 40%)}.sy div{display:flex;align-items:center;gap:18px;margin-top:28px}.sy em{width:76px;height:76px;border-radius:50%;background:#fff url(tools/spec/bloom-src/logo.svg) center/82% no-repeat}.sy b{font-weight:600}.sy span{opacity:.8}
.shop{position:absolute;left:50%;translate:-50% 0;bottom:110px;background:#fff;color:#0f4f2a;border-radius:99px;font-weight:600;font-size:46px;padding:32px 76px;z-index:9;white-space:nowrap}
.unit{position:absolute;left:400px;right:400px;top:30px;bottom:56px;background:#f7f8f9;border-radius:16px 16px 0 0;box-shadow:0 30px 60px rgba(30,40,60,.35)}.hdr{position:absolute;left:420px;right:420px;top:50px;height:350px;border-radius:12px;overflow:hidden}.hdr h2{position:absolute;left:60px;top:44px;font-size:142px;color:#fff6ef}.hdr small{font-size:1em;color:#0f4f2a}
.bay{position:absolute;background:linear-gradient(#5e2233,#b14a66 40%,#d87a93);box-shadow:inset 0 26px 34px rgba(40,0,14,.55)}.lip{position:absolute;height:52px;background:linear-gradient(#fff,#e3e7eb);box-shadow:0 10px 16px rgba(20,30,50,.3);z-index:4}.tag{position:absolute;top:5px;width:170px;height:42px;background:#0053e2;border-radius:4px;color:#fff;font:400 12.500px/1.25 T;font-style:normal;text-align:center;padding-top:5px}.tag b{display:block;font-weight:600}
.base{position:absolute;left:420px;right:420px;bottom:62px;height:150px;background:#0053e2;border-radius:0 0 4px 4px;display:flex;align-items:center;justify-content:space-between;padding:0 60px;z-index:5;font:600 46px T;letter-spacing:-.03em}.base img{height:66px}
.aisle{position:absolute;top:120px;bottom:90px;width:330px;background:repeating-linear-gradient(#b9c2cb 0 150px,#8f9aa5 150px 164px);filter:blur(9px);opacity:.8}.aisle.l{left:-40px}.aisle.r{right:-40px}
.big{font-size:270px!important;top:90px;color:#ffd3e6}'''
if __name__ == '__main__':
    want = sys.argv[1:] or list(A); x = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
    with sync_playwright() as p:
        b = p.chromium.launch(**({'executable_path':x} if os.path.exists(x) else {}))
        for n in want:
            w,h,html,q = A[n]; g = b.new_page(viewport={'width':w,'height':h}); t = f'/tmp/art-{n}.html'
            open(t,'w').write(f'<!doctype html><meta charset="utf-8"><base href="file://{R}/"><style>{CSS} body{{width:{w}px;height:{h}px}}</style><body>{html}</body>')
            g.goto('file://'+t); g.evaluate('document.fonts.ready'); im = Image.open(io.BytesIO(g.screenshot())).convert('RGB'); g.close()
            if h == 1920 and n != 'kv-tall': im = im.resize((720,1280), Image.LANCZOS)
            f = OUT/f'{n}.webp'
            while True:
                im.save(f, quality=q, method=6)
                if f.stat().st_size < 200_000 or q < 50: break
                q -= 6
            print(n, im.size, f.stat().st_size//1000, 'KB q', q)
        b.close()

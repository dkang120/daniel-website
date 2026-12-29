"""Builds assets/Bloom-Spec-Daniel-Kang.pdf (16:9 slides) from the drawings in work/bloom-spec/index.html.
Run: python3 tools/spec/deck.py   (needs playwright + chromium)"""
import re,os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));s=open(R+'/work/bloom-spec/index.html').read()
i=s.index('id="orange"');sym=s[s.rindex('<svg',0,i):s.index('</svg>',i)+6]
menu=s[s.index('class="bl-menu"'):s.index('class="bl-play"')]
D=re.findall(r'<div class="bl-arch" style="background:(#\w+)">(<svg.*?</svg>)</div><h3 class="bl-d">(.*?)</h3><span class="bl-tag">(.*?)</span><p>(.*?)</p>',menu,re.S);assert len(D)==6
burst=re.search(r'<p class="bl-burst bl-d">(<svg.*?</svg>)',s,re.S)[1]
dr={d[2]:d[1] for d in D}
VB={b:a for a,b in re.findall(r'viewBox="([^"]+)" aria-hidden="true" ><use href="#(\w+)"/>',s)}
f=lambda n,st='':f'<svg class="f" viewBox="{VB.get(n,"0 0 200 204")}" style="{st}"><use href="#{n}"/></svg>'
at=lambda n,x,y,w,r=0:f(n,f'position:absolute;left:{x}px;top:{y}px;width:{w}px;rotate:{r}deg')
M,G,P,L,C,Y,T='#ff0088','#205b31','#ffd3e6','#cfc8f7','#fdf4ea','#d8f20f','#bbe2b9'
S=[]
def add(bg,h,fg=G,c=''):S.append(f'<section class="{c}" style="background:{bg};color:{fg}">{h}<b class="pg">{len(S)+1}</b></section>')
hd=lambda h,p='',col='':f'<div class="hd"><h2 class="d" style="{"color:"+col if col else ""}">{h}</h2><p>{p}</p></div>'
bub=''.join(f'<i class="bub" style="left:{x}px;top:{y}px;width:{w}px;height:{w}px;{"background:#fff;border:0" if k else ""}"></i>' for x,y,w,k in[(520,70,34,0),(470,330,12,1),(1010,690,30,0),(1370,250,26,0),(250,330,18,0),(930,60,12,1),(1110,420,16,1),(420,700,22,0),(70,300,10,1)])
HOT='radial-gradient(90% 70% at 50% 108%,#ff7ac0 0,#ff0088 62%)'
add(HOT,bub+at('orange',70,80,185,-8)+at('cherry',262,470,200,-6)+at('lime',-45,410,150)+at('rasp',1085,480,170,10)+at('lemon',1345,350,150)+at('mint',905,40,90,18)
 +f'<h1 class="d">Pour<br>Decisions.</h1><div class="hero-d">{dr["Dirty Shirley"]}</div><div class="burst d">{burst}<span>Dry<br>January</span></div><p class="hs">Bloom Pop<br>January 4 to 31, 2027</p>',C,'cover')
# the line, as a billboard
add(Y,'<h2 class="d fz">Dry January,<br>but make it fizzy.</h2><div class="six6">'+''.join('<div>'+d[1].replace('stroke="#d8f20f"','stroke="#ff0088"')+'</div>' for d in D)+'</div>',G,'cover')
add(C,hd('The menu')+'<ul class="menu">'+''.join(f'<li><div class="arch" style="background:{b}">{v}</div><h3 class="d">{n}</h3><span class="tag">{t}</span><p>{p}</p></li>' for b,v,n,t,p in D)+'</ul>')
def ph(bg,fg,t,d='',i='',k=0,tot=5):
    return f'<li><div class="ph" style="background:{bg};color:{fg}">'+(f'<h4 class="d">{t}</h4>{dr[d]}<p>{i}</p>' if d else f'<em>{t}</em>')+f'<span class="n">{k}/{tot}</span></div></li>'
def show(bg,h,p,items):add(bg,hd(h,p)+'<ol class="phs">'+''.join(ph(*x,k=i) for i,x in enumerate(items,1))+'</ol>')
show(L,'For students','TikTok slideshow<br>18 to 24',[(M,'#fff','dry january mocktails for college girls on a budget'),(P,G,'Dirty Shirley','Dirty Shirley','Bloom Pop Shirley Temple, lime, 3 cherries, pebble ice'),(T,G,'Raspberry Fizz','Raspberry Fizz','Bloom Pop Raspberry Lemon, frozen raspberries, mint'),(Y,G,'Creamsicle','Creamsicle','Bloom Pop Orange, a splash of vanilla oat milk'),(G,'#fff','save this for girls’ night. Bloom Pop is at Walmart')])
show(P,'For the 9-to-5','TikTok slideshow<br>Young professionals, 22 to 30',[(G,'#fff','5 mocktails i make instead of a $16 after-work drink'),(T,G,'Office Shirley','Office Shirley','Bloom Pop Shirley Temple over ice, lemon twist, in a coupe'),(M,'#fff','Spritz-ish','Spritz-ish','Bloom Pop Orange, soda water, orange wheel'),(C,G,'Berry Mule','Berry Mule','Bloom Pop Raspberry Lemon, fresh ginger, lime'),(Y,G,'which one are you making friday? tell me below')])
# four rotating formats, shown as their first slides
fm=[(M,'#fff','cherry','Mocktail recipes','dry january mocktails that actually taste good'),(G,'#fff','lemon','Order vs. make','what i’d order vs. what i make now'),(P,G,'rasp','Dry January diary','week 2 of dry january, honest update'),(L,G,'orange','Flavor ranking','ranking every bloom pop flavor so you don’t have to')]
add(C,hd('Four hooks')+'<ul class="hk">'+''.join(f'<li><div style="background:{b};color:{c}"><em>{x}</em>{f(i)}</div><h3 class="d">{n}</h3></li>' for b,c,i,n,x in fm)+'</ul>')
add(M,at('rasp',1190,-50,260,14)+'<div class="two"><div class="fifty"><b class="d">50</b><p class="d">creators</p></div><ul class="who"><li style="background:#ffd3e6"><b class="d">Campus life</b>5K to 20K followers</li><li style="background:#d8f20f"><b class="d">Day in the life, 9-to-5</b>10K to 50K followers</li><li style="background:#bbe2b9"><b class="d">Recipes and mocktails</b>5K to 50K followers</li></ul></div>','#fff')
br=[('Make','3 photo slideshows a week'),('Include','Bloom Pop by slide 2, the flavor name, “at Walmart” and the paid-partnership label'),('Leave out','Alcohol, other sodas, health claims beyond the can'),('Sign off','A question, or “save this”'),('Pay','A flat fee per post, plus a bonus for the most saves')]
add(L,'<div class="brw"><div><h2 class="d big">The creator brief</h2>'+f('mint','width:190px;margin-top:60px;rotate:-10deg')+'</div><dl class="br">'+''.join(f'<div><dt class="d">{a}</dt><dd>{b}</dd></div>' for a,b in br)+'</dl></div>')
fr=['cherry','rasp','orange','lemon'];cal=''
for w in range(4):
    for d in range(7):
        n=4+w*7+d;cal+=f'<li style="{"background:"+Y+";color:"+G if d==0 else "background:"+P+";color:"+G if d<4 else "background:"+M+";color:#fff" if d==4 else ""}">{n}<small>{"Brief" if d==0 else "Post" if d<4 else "Recap" if d==4 else ""}</small>{f(fr[w]) if 0<d<4 else ""}</li>'
add(G,'<div class="calw"><h2 class="d big" style="color:#ffd3e6">Four weeks in January</h2><div><ol class="wk">'+''.join(f'<li>{x}</li>' for x in'Mon Tue Wed Thu Fri Sat Sun'.split())+f'</ol><ol class="cal">{cal}</ol></div></div>',C)
# paid: the ads themselves, with budget share and targeting
ad=[(f'<div class="ad" style="background:{HOT};color:#fff"><em>dry january mocktails for college girls on a budget</em>{dr["Dirty Shirley"]}</div>','60%','TikTok Spark Ads','Top 10% of posts by save rate, after 72 hours'),
 (f'<div class="ad sq" style="background:{Y}"><h4 class="d">Creamsicle</h4>{dr["Creamsicle"]}</div><div class="ad sq nx" style="background:{T}"></div>','25%','Instagram carousels','Women 21 to 30 into wellness and recipes'),
 (f'<div class="ad" style="background:{G};color:{C}"><h4 class="d">Find Bloom Pop at Walmart</h4>{dr["Raspberry Fizz"]}</div>','15%','Store-locator ads','Everyone who engaged')]
add(P,'<h2 class="d big">Paid</h2><ul class="ads">'+''.join(f'<li><div class="fr">{a}</div><div><b class="d">{n}</b><strong>{h}</strong><p>{t}</p></div></li>' for a,n,h,t in ad)+'</ul>')
add(Y,at('cherry',1235,-20,170,10)+'<h2 class="d big">Targets</h2><div class="tg"><div><b class="d">600</b><p>slideshows</p></div><div><b class="d">10M</b><p>organic views</p></div><div><b class="d">+25%</b><p>save rate, week 1 to week 4</p></div><div><b class="d">90%</b><p>of creator posts go live</p></div></div>')
add(HOT,at('cherry',70,90,220,-8)+at('orange',1190,60,200,8)+at('lime',1210,520,190)+at('rasp',90,500,190,-10)+'<div class="end"><h2 class="d">Save this for<br>girls’ night.</h2><p><a href="https://hidanielkang.com">hidanielkang.com</a></p></div>',C,'cover')
css='''@font-face{font-family:B;src:url(fonts/fraunces-black.woff2);font-weight:900}@font-face{font-family:T;src:url(fonts/lexend.woff2);font-weight:100 900}
@page{size:1440px 810px;margin:0}*{box-sizing:border-box;margin:0;padding:0}ul,ol{list-style:none}body{font:400 20px/1.45 T;-webkit-print-color-adjust:exact}
section{position:relative;width:1440px;height:810px;overflow:hidden;break-after:page;padding:64px 72px}section:last-of-type{break-after:auto}
.d{font-family:B;font-weight:900;letter-spacing:-.03em;line-height:.94}svg{display:block;overflow:visible}.pg{position:absolute;right:34px;bottom:26px;font:500 14px/1 T;opacity:.7}.cover .pg{display:none}
.hd{display:flex;justify-content:space-between;align-items:flex-end;gap:60px;margin-bottom:44px}.hd h2{font-size:92px;max-width:900px}.hd p{width:340px;flex:none;font-size:20px;padding-bottom:6px}
.big{font-size:104px}.lead{font-size:24px;line-height:1.45;margin-top:28px;max-width:540px}.sm{font-size:19px}.src{position:absolute;left:72px;bottom:28px;font-size:15px}
.tag{display:inline-block;padding:7px 11px;border-radius:5px;background:#ff0088;color:#fff;font-weight:600;font-size:13px;line-height:1;letter-spacing:.03em;text-transform:uppercase}
h1{position:absolute;left:0;right:0;top:118px;text-align:center;font-size:248px;line-height:.9!important;z-index:2}.hero-d{position:absolute;left:547px;bottom:-60px;z-index:3}.hero-d svg{height:460px;width:auto}
.burst{position:absolute;right:86px;top:92px;width:190px;height:190px;display:grid;place-items:center;text-align:center;color:#205b31;font-size:30px;z-index:4}.burst svg{position:absolute;inset:0;width:100%}.burst span{position:relative;rotate:-9deg}
.hs,.hb{position:absolute;bottom:34px;color:#fff;z-index:5}.hs{left:36px;width:320px;font-weight:500}.hb{right:36px;text-align:right;font-size:15px}.bub{position:absolute;border:2px solid rgba(255,255,255,.75);border-radius:50%}
.say{height:100%;display:grid;place-items:center;text-align:center}.say h2{font-size:110px;line-height:1.02;max-width:1240px}.say svg{display:inline-block;width:.86em;vertical-align:-.12em}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.g3 li{border-radius:28px;padding:30px}.st b{font-size:92px;display:block;margin-bottom:26px}.st strong{display:block;font-size:23px;line-height:1.3;font-weight:600;margin-bottom:8px}.st span{font-size:17px;line-height:1.4;display:block}.kick{font-size:42px;line-height:1.05;margin-top:42px;max-width:1120px}
.two{height:100%;display:grid;grid-template-columns:1fr 1fr;gap:80px;align-items:center;position:relative}.card{border-radius:32px;padding:44px}.card h3{font-size:58px;margin:26px 0;line-height:.98}.card p{font-size:21px}
.menu{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:18px}.arch{border-radius:200px 200px 20px 20px;height:366px;display:flex;align-items:flex-end;padding:0 11% 24px}.arch svg{width:100%}.menu h3{font-size:27px;margin:20px 0 12px;white-space:nowrap}.menu .tag{font-size:11px;padding:6px 8px}.menu p{font-size:16px;line-height:1.4;margin-top:12px}
.phs{display:grid;grid-template-columns:repeat(5,1fr);gap:18px}.phs li{min-width:0}.ph{position:relative;height:462px;border:7px solid #0e2616;border-radius:36px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:26px 16px 34px}.ph em{font-style:normal;font-weight:700;font-size:27px;line-height:1.16;letter-spacing:-.03em}.ph h4{font-size:36px}.ph svg{height:188px;width:auto;margin:20px 0 16px}.ph p{font-size:15px;line-height:1.35;font-weight:500}.mk{position:absolute;top:16px;left:16px;background:#0e2616;color:#fff;border-radius:99px;font-size:12px;padding:5px 10px;line-height:1}.n{position:absolute;right:18px;bottom:14px;font-size:13px;font-weight:600}
.notes{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;text-align:center;margin-top:16px;font-size:17px;font-weight:500}
.who{display:grid;gap:18px;color:#205b31;position:relative}.who li{border-radius:28px;padding:32px 34px;font-size:20px}.who b{display:block;font-size:46px;margin-bottom:10px}
.calw{display:grid;grid-template-columns:420px 1fr;gap:64px;height:100%;align-items:center}.calw .big{font-size:88px}.calw dl{margin-top:34px;font-size:19px}.calw dt{font-weight:600;color:#d8f20f;margin-top:16px}.wk,.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:9px}.wk{font-size:15px;margin-bottom:10px}.cal li{position:relative;height:128px;border-radius:16px;background:rgba(255,255,255,.09);padding:10px 13px;font-weight:600;font-size:16px;overflow:hidden}.cal small{position:absolute;left:13px;bottom:10px;font-size:15px}.cal svg{position:absolute;right:9px;bottom:26px;width:52px}
.six{height:100%;display:flex;flex-direction:column;justify-content:center}.six b{font-size:500px;line-height:.8;letter-spacing:-.05em}.six p{font-size:30px;line-height:1.35;font-weight:500;margin-top:56px;max-width:780px}
.tb{border-top:3px solid}.tb li{display:grid;grid-template-columns:1.05fr 1.2fr 1.15fr;gap:36px;align-items:center;border-bottom:3px solid;height:118px;font-size:20px;line-height:1.35}.tb b{font-size:42px}.tk li{grid-template-columns:.75fr 1.6fr 1fr;height:96px}.tk b{font-size:44px}
.ck{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.ck li{background:#fdf4ea;border-radius:28px;height:236px;padding:28px 30px;font-size:26px;line-height:1.25;font-weight:500;display:flex;flex-direction:column;justify-content:space-between}.ck b{font-size:66px;color:#ff0088}
.brw{display:grid;grid-template-columns:1fr 1.45fr;gap:70px;height:100%;align-items:center}.br{background:#fdf4ea;border-radius:32px;padding:18px 44px}.br>div{display:grid;grid-template-columns:180px 1fr;gap:20px;align-items:center;min-height:118px;border-bottom:2px solid #205b31}.br>div:last-child{border:0}.br dt{font-size:36px}.br dd{font-size:21px;line-height:1.4}
.pd li{height:470px;display:flex;flex-direction:column}.pd li>div{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:auto}.pd svg{width:120px}.pd b{font-size:88px}.pd h3{font-size:44px;margin-bottom:16px}.pd p{font-size:19px;line-height:1.4}.pd li p{min-height:4.2em}
.nop{padding:0}.wb{display:grid;grid-template-columns:1fr 1fr;height:100%}.wb>div{padding:72px}.wb h2{font-size:92px;margin-bottom:56px}.wb li{font-size:25px;line-height:1.35;padding:22px 0;border-top:2px solid}.nop .pg{color:#fff}
.fz{white-space:nowrap;font-size:158px;margin-left:-40px;margin-right:-40px;text-align:center;margin-top:-6px;line-height:.92}.six6{position:absolute;left:40px;right:40px;top:452px;height:350px;display:grid;grid-template-columns:repeat(6,1fr);gap:0;align-items:end}.six6 svg{width:100%;height:330px;transform:translateY(34px) scale(1.14)}
.hk{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}.hk li>div{position:relative;height:468px;border-radius:30px;padding:34px 28px;overflow:hidden}.hk em{font-style:normal;font-weight:700;font-size:33px;line-height:1.14;letter-spacing:-.03em;display:block}.hk svg{position:absolute;width:210px;right:-22px;bottom:-26px}.hk h3{font-size:32px;margin-top:20px}
.fifty b{display:block;font-size:430px;line-height:.78;letter-spacing:-.05em}.fifty p{font-size:104px;margin-top:44px}
.ads{display:grid;grid-template-columns:1fr 1.1fr 1fr;gap:30px;margin-top:26px}.ads li:nth-child(2){grid-template-columns:264px 1fr}.ads li{display:grid;grid-template-columns:230px 1fr;gap:20px;align-items:end}.ads .fr{position:relative;height:540px;display:flex;align-items:flex-end}.ad{position:relative;z-index:1;width:230px;height:520px;border-radius:28px;padding:30px 20px 0;overflow:hidden;text-align:center;display:flex;flex-direction:column;justify-content:space-between}.ad em{font-style:normal;font-weight:700;font-size:24px;line-height:1.14;letter-spacing:-.03em}.ad h4{font-size:36px}.ad svg{width:220px;margin:0 -15px -34px}.ad.sq{height:290px;padding-top:22px;border-radius:14px}.ad.sq h4{font-size:32px}.ad.sq svg{width:158px;margin:0 auto -14px}.ad.nx{position:absolute;left:238px;bottom:0;width:26px;border-radius:14px 0 0 14px;padding:0}
.ads b{font-size:76px;display:block}.ads strong{display:block;font-size:21px;line-height:1.2;margin:14px 0 6px;font-weight:600}.ads p{font-size:16px;line-height:1.35}
.tg{display:grid;grid-template-columns:1.12fr 1fr;gap:34px 60px;margin-top:40px}.tg b{font-size:232px;line-height:.82;letter-spacing:-.05em;display:block}.tg p{font-size:25px;font-weight:500;margin-top:16px}
.end{position:relative;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff}.end h2{font-size:160px;color:#fdf4ea}.end p{font-size:34px;font-weight:600;margin:44px 0 0}.end a{color:#fff;text-underline-offset:7px}.end small{position:absolute;bottom:-20px;font-size:14px;max-width:860px}'''
h=f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Pour Decisions: a Bloom Pop spec · Daniel Kang</title><base href="file://{R}/"><style>{css}</style><body><div style="position:absolute;width:0;height:0;overflow:hidden">{sym}</div>{"".join(S)}</body></html>'
t='/tmp/bloom-deck.html';open(t,'w').write(h);out=sys.argv[1] if len(sys.argv)>1 else R+'/assets/Bloom-Spec-Daniel-Kang.pdf'
with sync_playwright() as p:
    x='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';b=p.chromium.launch(**({'executable_path':x} if os.path.exists(x) else {}));g=b.new_page(viewport={'width':1440,'height':810});g.goto('file://'+t);g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
    print([ (i+1,o) for i,o in enumerate(g.evaluate("[...document.querySelectorAll('section')].map(s=>{let r=s.getBoundingClientRect(),m=0;s.querySelectorAll('p,li,h2,h3,h4,dd,small,.notes').forEach(e=>{if(e.closest('.bub'))return;let q=e.getBoundingClientRect();m=Math.max(m,q.bottom-r.top,q.right-r.left-630)});return Math.round(m)})")) if o>785])
    g.pdf(path=out,width='1440px',height='810px',print_background=True,prefer_css_page_size=True);b.close()
import pikepdf
with pikepdf.open(out,allow_overwriting_input=True) as d:
    for q in d.pages:
        t=float(q.mediabox[3]);q.mediabox=[0,t-607.5,1080,t];q.cropbox=q.mediabox
    d.save(out)

import sys,json,subprocess
sys.argv=['x'];sys.path.insert(0,'/tmp/w/s')
import art2 as a
from art2 import *
O='file:///tmp/w/o/';PK,GR,MG,OG,WG='#F391B6','#0F5A2F','#E22B84','#EE6A1E','#2C9A45'
X=css+f'''.S{{position:relative;width:1920px;height:1080px;overflow:hidden;color:{CR};break-after:page}}.S>*{{position:absolute}}.S:last-child{{break-after:auto}}.im{{background-size:cover;background-position:center}}
.l{{font:500 30px/1.42 L;letter-spacing:-.005em}}.l b{{font-weight:700}}h2{{font:900 100px/.9 H;letter-spacing:-.022em}}h3{{font:900 46px/1 H;letter-spacing:-.01em}}.r{{border-radius:34px;overflow:hidden}}.r img,.f img{{display:block;width:100%}}a{{color:inherit;text-decoration:none}}'''
def S(bg,h): return f'<section class="S" style="background:{bg}">{h}</section>'
def full(j,pos='center',size='cover'): return S('#222',f'<div class="im" style="inset:0;background-image:url({O}{j}.jpg);background-position:{pos};background-size:{size}"></div>')
def pic(n,x,y,w,cl='r',st=''): return f'<div class="{cl}" style="left:{x}px;top:{y}px;width:{w}px;{st}"><img src="{O}{n}.jpg"></div>'
def t(h,x,y,w=600,st=''): return f'<div class="l" style="left:{x}px;top:{y}px;width:{w}px;{st}">{h}</div>'
def H2(h,x,y,f=100,st=''): return f'<h2 style="left:{x}px;top:{y}px;font-size:{f}px;{st}">{h}</h2>'
D=[]
D.append(S(C['p_shir'][0],hd(KM,130,330,880)+box('p_shir',1070,60,1180)+lg(130,860,250)))
D.append(full('M1','50% 30%'));D.append(full('M2','50% 38%'))
D.append(S('#222',f'<div class="im" style="left:0;top:0;width:900px;height:1080px;background-image:url({O}M3.jpg);background-position:42% 40%"></div><div class="im" style="left:900px;top:0;width:1020px;height:1080px;background-image:url({O}M4.jpg);background-position:38% 50%"></div>'))
D.append(S(GR,''.join(pic(n,120+i*580,130,520,'r','background:#fff;border-radius:22px') for i,n in enumerate(['post-st','post-co','post-wl']))))
D.append(S(CR,H2('Keep swiping',90,110,150,f'color:{MG}')+''.join(pic(f'car{i+1}',i*480,390,480,'f') for i in range(4))+f'<div class="l" style="left:90px;top:300px;color:{GR}">Instagram carousel</div>'))
D.append(S(MG,H2('Show me your<br>shared fridge',100,124,116)+t('<b>TikTok.</b> 50 creators open the fridge and point at whoever has been stealing their Bloom.',104,400,700,'font-size:38px;line-height:1.36')+t('<b>First shot</b><br>The fridge, already open',104,680,340)+t('<b>Second shot</b><br>The missing can',470,680,340)+t('<b>Caption</b><br>Tag the roommate',104,840,340)+t('<b>Everyone else</b><br>Stitch it with your own fridge',470,840,380)+pic('tt1',960,96,430,'r','height:764px')+pic('tt2',1420,220,430,'r','height:764px')))
def pay(n,x,pc,h,d,col,w=290): 
    return f'<div style="left:{x}px;top:0;width:640px;height:1080px;background:{col}"></div>'+f'<div class="r" style="left:{x+60}px;top:90px;width:{w}px;height:515px;border-radius:26px"><img src="{O}{n}.jpg" style="height:515px;object-fit:cover"></div>'+H2(pc,x+56,650,170)+t(f'<b>{h}</b><br>{d}',x+60,830,520)
D.append(S(PK,pay('tt1',0,'60%','TikTok Spark Ads','The top 10% of fridge posts by saves, boosted after 72 hours',MG)+pay('car2',640,'25%','Instagram carousel','Students 18 to 24 who follow soda, snacks and dorm hauls',GR,412)+pay('sty-st',1280,'15%','Instagram Stories','Everyone who engaged, sent to the nearest Walmart',OG)))
WK=[('ig-st',PK,'January 11','Shirley Temple','Billboards and bus stops go up as campuses fill back up'),('ig-rl',MG,'January 18','Raspberry Lemonade','The carousel posts. The first fridges turn into ads'),('ig-co',OG,'January 25','Classic Orange','Fridge part two: the missing can'),('ig-wl',WG,'February 1','Watermelon Lime','Stories send everyone to Walmart')]
D.append(S(GR,''.join(f'<div style="left:{i*480}px;top:0;width:480px;height:1080px;background:{c}"></div>'+pic(n,i*480,0,480,'f')+f'<h3 style="left:{i*480+40}px;top:660px;width:420px">{d}</h3>'+t(f'<b>{f}</b><br>{x}',i*480+40,740,400,'color:'+GR if i==0 else '') for i,(n,c,d,f,x) in enumerate(WK))))
WHO=[('Campus life','5K to 20K followers'),('Roommates who post together','5K to 50K followers'),('Fridge restocks','10K to 50K followers')]
BR=[('Make','3 videos a week for 4 weeks'),('Show','The fridge and the flavor in the first 2 seconds'),('Say','“At Walmart,” with the paid partnership label on'),('Skip','Other sodas and health claims beyond the can'),('Pay','Flat fee per post, plus a bonus for the most saves')]
D.append(S(OG,H2('50 creators',100,120,142)+''.join(t(f'<b style="font:900 50px/1.1 H">{x}</b><br>{y}',104,390+i*170,760,'font-size:34px') for i,(x,y) in enumerate(WHO))+f'<div style="left:960px;top:0;width:960px;height:1080px;background:{CR}"></div>'+''.join(f'<h3 style="left:1050px;top:{134+i*172}px;color:{OG};font-size:54px">{x}</h3>'+t(y,1260,132+i*172,570,f'color:#2a1a10;font-size:36px') for i,(x,y) in enumerate(BR))))
TG=[('10M','organic views',PK),('600','fridge videos',GR),('+25%','save rate, week 1 to week 4',MG),('90%','of creator posts go live',OG)]
D.append(S(PK,''.join(f'<div style="left:{(i%2)*960}px;top:{(i//2)*540}px;width:960px;height:540px;background:{c}"></div>'+H2(n,(i%2)*960+90,(i//2)*540+120,250)+t(x,(i%2)*960+100,(i//2)*540+385,800,'font-size:42px'+(';color:'+GR if i==0 else '')) for i,(n,x,c) in enumerate(TG))))
D.append(S(C['p_tumb'][0],hd('Get Your<br>Own',130,300,760)+box('p_tumb',1080,-40,1240)+lg(135,840,250)+'<a class="l" href="https://hidanielkang.com" style="left:137px;top:970px">hidanielkang.com</a>'))
h=f'<!doctype html><html lang=en><meta charset=utf8><title>Not for Roommates · Bloom Pop</title><style>@page{{size:1920px 1080px;margin:0}}html{{-webkit-print-color-adjust:exact}}{X}</style><body>{"".join(D)}{FIT}</body></html>'
open(W+'o/deck.html','w').write(h)
open(W+'s/deck.js','w').write('''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file:///tmp/w/o/deck.html');await p.evaluate(()=>document.fonts.ready.then(()=>1));await p.waitForTimeout(500);const s=await p.$$('.S');for(let i=0;i<s.length;i++)await s[i].screenshot({path:'/tmp/w/o/D'+String(i+1).padStart(2,'0')+'.png'});await p.pdf({path:'/tmp/w/o/deck.pdf',width:'1920px',height:'1080px',printBackground:true,preferCSSPageSize:true});await b.close()})()''')
subprocess.run(['node',W+'s/deck.js'],check=True)

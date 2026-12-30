import sys,numpy as np,json,subprocess
from PIL import Image
W='/tmp/w/';F='file:///home/user/daniel-website/fonts/'
# product cut-outs: p_* so names never collide with ads
SRC=dict(p_shir='4',p_oran='5',p_wmel='6',p_one='7',p_tumb='8',p_trio='2',p_twin='3')
C={}
def key(n,out):
    im=Image.open(f'{W}r/f{n}.png').convert('RGB');a=np.array(im).astype(float);b=np.median(a[:30].reshape(-1,3),0);d=np.abs(a-b).max(2);al=np.clip((d-3)/14,0,1)
    Image.fromarray(np.dstack([a,al*255]).astype('uint8')).save(out)
    ys,xs=np.where(al>.6);return ['#%02x%02x%02x'%tuple(int(x) for x in b),im.size,[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())]]
import os
if 'key' in sys.argv or not os.path.exists(W+'o/keys.json'):
    for k,n in SRC.items():
        if os.path.exists(f'{W}r/f{n}.png'): C[k]=key(n,f'{W}o/{k}.png')
    json.dump(C,open(W+'o/keys.json','w'))
C=json.load(open(W+'o/keys.json'))
for k in SRC:
    if k not in C: C[k]=C['p_shir']
CR='#FFF1DC';LOGO='file:///tmp/w/logo.svg'
css=f'''@font-face{{font-family:H;src:url({F}fraunces-black.woff2)}}@font-face{{font-family:L;src:url({F}lexend.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{background:#0000}}.b{{position:relative;overflow:hidden;color:{CR}}}.b>*{{position:absolute}}h1{{font:900 100px/.84 H;letter-spacing:-.022em;white-space:nowrap}}h1 span{{display:inline-block}}p{{font:900 10px/1 H;white-space:nowrap}}.s{{font-family:L;font-weight:500}}.lg{{-webkit-mask:url({LOGO}) center/contain no-repeat;background:{CR};aspect-ratio:792/288}}'''
FIT='<script>document.fonts.ready.then(()=>document.querySelectorAll("[data-w]").forEach(e=>{let m=0;const r=document.createRange();r.selectNodeContents(e);m=Math.max(...[...r.getClientRects()].map(q=>q.width));e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*e.dataset.w/m+"px"}))</script>'
def hd(t,x,y,w,al='left',st=''): 
    c='transform:translateX(-50%);text-align:center;' if al=='center' else ''
    return f'<h1 data-w="{w}" style="left:{x}px;top:{y}px;{c}{st}">{t}</h1>'
def sub(t,x,y,f,al='center',cl=''): return f'<p class="{cl}" style="left:{x}px;top:{y}px;font-size:{f}px;{"transform:translateX(-50%)" if al=="center" else ""}">{t}</p>'
def lg(x,y,w,extra=''): return f'<div class="lg" style="left:{x}px;top:{y}px;width:{w}px;{extra}"></div>'
def lock(cx,y,w,t='Prebiotic Soda'): return lg(cx-w/2,y,w)+sub(t,cx,y+w*.41,w*.142)
def box(k,x,y,h,extra=''):
    """place cut-out so the product's own bounding box starts at x,y with height h"""
    a,b,c,d=C[k][2];z=h/(d-b);return f'<img src="file:///tmp/w/o/{k}.png" style="left:{x-a*z:.1f}px;top:{y-b*z:.1f}px;width:{C[k][1][0]*z:.1f}px;{extra}">'
def bw(k,h): a,b,c,d=C[k][2];return (c-a)*h/(d-b)
A={}
def art(n,w,h,k,html): A[n]=(w,h,f'<div class="b" id="a" style="width:{w}px;height:{h}px;background:{C[k][0]}">{html}</div>')
KM='Kids’ Menu<br>Adult Money'
def make():
    # 14x48 board: headline 30% wide at 10%, glass and can centre-right, lockup .775-.95
    H=1600;X=1390;Y=-390
    art('wide',3360,980,'p_shir',hd(KM,325,262,1010)+box('p_shir',X,Y,H)+lock(2870,330,440))
    A['wide-ext']=(3360,1500,f'<div class="b" id="a" style="width:3360px;height:1500px"><div style="left:0;top:0;width:3360px;height:522px;overflow:hidden">{box("p_shir",X,520+Y,H,"position:absolute")}</div></div>')
    art('lineup',3360,980,'p_trio',lg(865-215,150,430)+hd('Not for Roommates',865,430,1390,'center')+sub('I counted.',865,690,92)+box('p_trio',1690,85,1230))
    art('shel',1360,2000,'p_twin',hd('Fine, Two',680,150,990,'center')+sub('Still only 6g of sugar.',680,425,62)+box('p_twin',120,560,1800)+lg(70,1850,250))
    art('shel2',1360,2240,'p_oran',hd('4 Whole<br>Grams',110,150,1010)+sub('of sugar. relax.',118,655,72,'left')+box('p_oran',95,800,1480)+lg(985,650,260))
    art('ig-st',1080,1350,'p_shir',hd(KM,70,70,800)+box('p_shir',150,300,1230))
    art('ig-co',1080,1350,'p_oran',hd('4 Whole Grams',540,75,940,'center')+sub('relax.',540,225,64)+box('p_oran',120,330,1230))
    art('ig-wl',1080,1350,'p_wmel',hd('No Seeds',540,70,800,'center')+sub('we checked.',540,262,64)+box('p_wmel',120,340,1220))
    art('ig-rl',1080,1350,'p_twin',hd('Fine, Two',540,70,800,'center')+sub('still only 6g of sugar',540,268,54)+box('p_twin',150,385,1240))
    art('ig-all',1080,1350,'p_trio',hd('Not for<br>Roommates',540,75,860,'center')+box('p_trio',75,440,790)+sub('I counted.',540,1255,56))
    for i,(k,t,w,x,y,h) in enumerate([('p_one','One',430,0,400,860),('p_twin','Fine, Two',820,0,370,1180),('p_tumb','Okay, Three',900,0,300,1230)],1):
        art(f'car{i}',1080,1350,k,hd(t,540,75,w,'center')+box(k,540-bw(k,h)/2,y,h))
    A['car4']=(1080,1350,f'<div id="a" style="width:1080px;height:1350px;background:url({W}r/f9.png) 50% 62%/1080px auto"></div>')
    AV=f'<i style="width:88px;height:88px;border-radius:50%;background:#0F5A2F url({LOGO}) center/76% no-repeat;display:block"></i>'
    def story(n,k,h,s,x,y,ht,w=880,cta='Find it near you'):
        A[n]=(1080,1920,f'''<div class="b" id="a" style="width:1080px;height:1920px;background:{C[k][0]}">{hd(h,540,265,w,'center')}{s}{box(k,x,y,ht)}
<div style="left:32px;right:32px;top:28px;height:6px;border-radius:9px;background:#fff9"><i style="display:block;width:38%;height:6px;border-radius:9px;background:#fff"></i></div>
<div style="left:36px;top:62px;display:flex;gap:22px;align-items:center;font:500 34px/1.25 L;color:#fff">{AV}<span>bloomnu<br><span style="font-size:28px">Sponsored</span></span></div>
<div style="left:50%;bottom:70px;transform:translateX(-50%);background:#fff;color:#111;border-radius:99px;padding:30px 64px;font:500 38px/1 L;white-space:nowrap">{cta}</div></div>''')
    story('sty-st','p_shir',KM,'',130,520,1210)
    story('sty-co','p_oran','4 Whole Grams',sub('relax.',540,420,70),140,560,1140)
    story('sty-wl','p_wmel','No Seeds',sub('we checked.',540,460,70),140,590,1110,800)
    # TikTok: fridge, two beats
    I='#fff'
    def tt(n,img,cap,desc):
        ic=lambda p,t:f'<div style="text-align:center;font:500 27px/1.2 L;margin-bottom:34px"><svg width="70" height="70" viewBox="0 0 24 24" fill="#fff">{p}</svg><br>{t}</div>'
        A[n]=(1080,1920,f'''<div class="b" id="a" style="width:1080px;height:1920px;color:#fff;background:url({W}r/{img}.png) center/cover"><div style="inset:auto 0 0 0;height:560px;background:linear-gradient(#0000,#000a)"></div><div style="inset:0 0 auto 0;height:330px;background:linear-gradient(#0009,#0000)"></div>
<div style="left:0;right:0;top:56px;text-align:center;font:500 36px/1 L;text-shadow:0 1px 8px #0006"><span style="opacity:.75">Following</span> &nbsp; <b style="border-bottom:5px solid #fff;padding-bottom:12px">For You</b></div>
<div style="left:0;right:0;top:268px;text-align:center;font:600 62px/1.5 L"><span style="background:#fff;color:#111;padding:8px 26px;border-radius:16px;-webkit-box-decoration-break:clone">{cap}</span></div>
<div style="right:30px;bottom:250px;width:110px;filter:drop-shadow(0 2px 7px #000b)"><i style="display:block;width:104px;height:104px;border-radius:50%;border:4px solid #fff;background:#0F5A2F url({LOGO}) center/76% no-repeat;margin-bottom:44px"></i>{ic('<path d="M12 21s-9-5.6-9-12a5 5 0 0 1 9-3 5 5 0 0 1 9 3c0 6.400-9 12-9 12z"/>','')}{ic('<path d="M12 3C6.500 3 2 6.600 2 11c0 2.500 1.400 4.700 3.700 6.200L5 21l4.300-2.300c.9.200 1.800.3 2.700.3 5.500 0 10-3.600 10-8s-4.500-8-10-8z"/>','')}{ic('<path d="M6 3h12v18l-6-4.500L6 21z"/>','')}</div>
<div style="left:40px;bottom:120px;font:500 38px/1.4 L"><b>bloomnu</b><br>{desc}</div></div>''')
    tt('tt1','f9','show me your shared fridge','first one to touch it pays rent')
    tt('tt2','f9b','there were three.','comment who you think it was')
if __name__=='__main__':
    make();only=[a for a in sys.argv[1:] if a!='key'];J=[]
    for n,(w,h,t) in A.items():
        if only and n not in only: continue
        open(f'{W}o/{n}.html','w').write(f'<meta charset=utf8><style>{css}</style>{t}{FIT}');J.append([n,w,h])
    json.dump(J,open(W+'o/j.json','w'));subprocess.run(['node',W+'s/shot.js'],check=True)

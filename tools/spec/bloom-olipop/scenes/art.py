import sys,base64,numpy as np
from PIL import Image
import json,subprocess
W='/tmp/w/';F='file:///home/user/daniel-website/fonts/'
q=sys.argv[1] if len(sys.argv)>1 else 'f'
# products: key background into soft alpha so shots sit on the exact flat color and can break the frame
def key(n,bg,out):
    im=Image.open(f'{W}r/{n}.png').convert('RGB');a=np.array(im).astype(float);b=np.median(a[:30].reshape(-1,3),0);d=np.abs(a-b).max(2);al=np.clip((d-3)/14,0,1)
    # fill holes: anything between first and last product pixel in both axes stays opaque
    from PIL import ImageFilter
    m=Image.fromarray((al*255).astype('uint8'));Image.fromarray(np.dstack([a,np.array(m)]).astype('uint8')).save(out);return '#%02x%02x%02x'%tuple(int(x) for x in b),im.size
C={}
for k,n in(('hug','1'),('three','2'),('twin','3')): C[k]=key(q+n,None,f'{W}o/{k}.png')
print(C)
CR='#FFF1DC'
css=f'''@font-face{{font-family:H;src:url({F}fraunces-black.woff2)}}@font-face{{font-family:L;src:url({F}lexend.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{background:#0000}}.b{{position:relative;overflow:hidden;color:{CR}}}.b>*{{position:absolute}}h1{{font:900 10px/.8 H;letter-spacing:-.018em;white-space:nowrap}}p{{font:900 10px/1 H;white-space:nowrap}}.s{{font-family:L;font-weight:500}}.lg{{-webkit-mask:url(file:///tmp/w/logo.svg) center/contain no-repeat;background:{CR}}}.lg.x{{aspect-ratio:792/288}}'''
def lock(cx,y,w,t='Prebiotic Soda',ts=.112): 
    return f'<div class="lg x" style="left:{cx-w/2}px;top:{y}px;width:{w}px"></div><p style="left:{cx}px;top:{y+w*.40}px;transform:translateX(-50%);font-size:{w*ts*1.35}px">{t}</p>'
def img(k,x,y,s,extra=''): 
    w,h=C[k][1];z=s*800/1600 if False else s
    return f'<img src="file:///tmp/w/o/{k}.png" style="left:{x}px;top:{y}px;width:{w*z}px;{extra}">'
A={}
def art(n,w,h,k,html): A[n]=(w,h,f'<div class="b" id="a" style="width:{w}px;height:{h}px;background:{C[k][0]}">{html}</div>')
hug2=lambda x,y,f:f'<h1 style="left:{x}px;top:{y}px;font-size:{f}px">Shirley<br>You Jest</h1>'
# 14x48 board, 3360x980: numbers are fractions measured off the Olipop board
s=.86
art('wide',3360,980,'hug',hug2(325,228,272).replace('font-size','line-height:.86;font-size')+img('hug',1250,-310,s)+lock(2890,330,400))
A['wide-ext']=(3360,1500,f'<div id="a" style="position:relative;width:3360px;height:1500px;overflow:hidden">{img("hug",1250,520-310,s,"position:absolute;clip-path:inset(0 0 81.9% 0)")}</div>')
art('lineup',3360,980,'three',lock(840,150,470,'')+f'<h1 style="left:840px;top:455px;transform:translateX(-50%);font-size:148px;letter-spacing:-.01em">Three’s Company</h1><p style="left:840px;top:668px;transform:translateX(-50%);font-size:84px">3 to 4g sugar</p>'+img('three',1457,-145,1.02))
art('port',1600,2000,'hug',hug2(215,120,300)+img('hug',-85,555,.98))
art('land',1600,1200,'hug',hug2(70,190,208)+img('hug',560,-120,1.12)+lock(400,740,390))
art('shel',1360,2000,'twin','<h1 style="left:680px;top:150px;transform:translateX(-50%);font-size:235px">Plus One</h1><p class="s" style="left:680px;top:385px;transform:translateX(-50%);font-size:50px">Raspberry Lemonade. 3g sugar.</p>'+img('twin',70,300,1.08)+f'<div class="lg x" style="left:60px;bottom:60px;width:230px"></div>')
AV=f'<i style="width:88px;height:88px;border-radius:50%;box-shadow:0 0 0 3px #fff;background:#0F5A2F url(file:///tmp/w/logo.svg) center/76% no-repeat;display:block"></i>'
A['story']=(1080,1920,f'''<div class="b" id="a" style="width:1080px;height:1920px;background:{C["hug"][0]}">{hug2(120,250,214)}{img("hug",-62,560,.74)}
<div style="left:32px;right:32px;top:28px;height:6px;border-radius:9px;background:#fff9"><i style="display:block;width:38%;height:6px;border-radius:9px;background:#fff"></i></div>
<div style="left:36px;top:62px;display:flex;gap:22px;align-items:center;font:500 34px/1.25 L;color:#fff">{AV}<span>bloomnu<br><span style="font-size:28px">Sponsored</span></span></div>
<div style="left:50%;bottom:70px;transform:translateX(-50%);background:#fff;color:#111;border-radius:99px;padding:30px 64px;font:500 38px/1 L;white-space:nowrap">Find it near you</div></div>''')
# post and Story versions of the other two ads, same lines and shots
def cen(t,y,f,w=1080): return f'<h1 style="left:{w/2}px;top:{y}px;transform:translateX(-50%);text-align:center;line-height:.86;font-size:{f}px">{t}</h1>'
def subl(t,y,f,w=1080,c='s'): return f'<p class="{c}" style="left:{w/2}px;top:{y}px;transform:translateX(-50%);font-size:{f}px">{t}</p>'
RL='Raspberry Lemonade. 3g sugar.'
art('post2',1080,1350,'twin',cen('Plus One',84,190)+subl(RL,274,41)+img('twin',20,150,.92))
art('post3',1080,1350,'three',cen('Three’s<br>Company',84,186)+subl('3 to 4g sugar',442,62,c='')+img('three',-92,470,.632))
UI=A['story'][2][A['story'][2].index('<div style="left:32px'):-6]
def sty(n,k,h): A[n]=(1080,1920,f'<div class="b" id="a" style="width:1080px;height:1920px;background:{C[k][0]}">{h}{UI}</div>')
sty('story2','twin',cen('Plus One',262,190)+subl(RL,452,41)+img('twin',-22,350,.98))
sty('story3','three',cen('Three’s<br>Company',262,186)+subl('3 to 4g sugar',620,62,c='')+img('three',-92,790,.632))
only=sys.argv[2:];J=[]
for n,(w,h,t) in A.items():
    if only and n not in only: continue
    open(f'{W}o/{n}.html','w').write(f'<meta charset=utf8><style>{css}</style>{t}');J.append([n,w,h])
json.dump(J,open(W+'o/j.json','w'));subprocess.run(['node',W+'s/shot.js'],check=True)

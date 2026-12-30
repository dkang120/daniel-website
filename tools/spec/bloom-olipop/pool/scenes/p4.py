# towels on loungers. usage: p4.py in out colA colB
import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy.ndimage import gaussian_filter as gf
import subprocess
inp,out,ca,cb=sys.argv[1:5]
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.
im=np.asarray(Image.open(inp).convert('RGB')).astype(float)/255;H,W=im.shape[:2];k=2400/1300
Q=[((273,1122),(318,1142),(243,1300),(198,1281)),((357,1160),(403,1177),(345,1343),(292,1322)),((502,1167),(553,1167),(568,1345),(517,1347)),((616,1168),(660,1158),(718,1322),(670,1340)),((787,1132),(826,1104),(932,1232),(885,1258)),((853,1065),(888,1039),(1000,1168),(960,1194)),((403,12),(442,14),(449,181),(398,180)),((502,18),(548,18),(545,181),(494,181))]
svg=open('logo.svg').read()
open('/tmp/w/lg.svg','w').write(svg.replace('fill:white','fill:black'))
import os
if not os.path.exists('lg.png'):
    subprocess.run(['node','-e',"const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1584,height:576}});await p.setContent('<body style=\"margin:0;background:#fff\"><img src=\"data:image/svg+xml;base64,'+require('fs').readFileSync('/tmp/w/lg.svg').toString('base64')+'\" style=\"width:1584px;display:block\">');await p.waitForTimeout(300);await p.screenshot({path:'/tmp/w/lg.png'});await b.close()})()"],check=True)
L=1-np.asarray(Image.open('lg.png').convert('L'))/255.;ys,xs=np.where(L>.5);L=L[ys.min():ys.max()+1,xs.min():xs.max()+1]
rng=np.random.default_rng(2)
def homog(s,d):
    A=[];b=[]
    for (x,y),(u,v) in zip(s,d): A+= [[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];b+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(b,float))
for i,q in enumerate(Q):
    if i in(3,5,6): continue
    q=[np.array(p,float)*k for p in q];a,b,c,d=q
    t0,t1=[(.17,.78),(.24,.86),(.20,.81),(.12,.70),(.26,.84),(.19,.80),(.16,.74),(.30,.90)][i];tw_=[(.03,-.05),(-.06,.04),(.02,.02),(.10,-.07),(-.03,.05),(.05,.0),(-.04,.06),(.08,-.02)][i]
    lerp=lambda p,r,t:p+(r-p)*t
    A,B,C,D=lerp(a,d,t0),lerp(b,c,t0),lerp(b,c,t1),lerp(a,d,t1)
    ex=(B-A)*.10;v=B-A;A=A+v*tw_[0];B=B+v*tw_[0]+(D-A)*.02*(i%3-1);C=C+v*tw_[1];D=D+v*tw_[1];A=A-ex;D=D-ex;B=B+ex;C=C+ex
    tw,th=360,900
    base,ink=(hx(ca),hx(cb)) if i%2==0 else (hx(cb),hx(ca))
    T=np.ones((th,tw,3))*base
    # woven stripe bands at each end
    for y0,h in((40,16),(66,16),(th-56,16),(th-82,16)): T[y0:y0+h]=ink
    lw=int(560);lg=np.asarray(Image.fromarray((L*255).astype('uint8')).resize((lw,int(lw*L.shape[0]/L.shape[1])),Image.LANCZOS)).astype(float)/255
    lg=np.rot90(lg,3 if i in(0,1,2,3,4,5) else 1)
    y0=(th-lg.shape[0])//2;x0=(tw-lg.shape[1])//2;m=np.zeros((th,tw));m[y0:y0+lg.shape[0],x0:x0+lg.shape[1]]=lg;T=T*(1-m[...,None])+ink*m[...,None]
    # soft folds
    f=gf(rng.normal(size=(th,tw)),(70,14));f=f/f.std();g=gf(rng.normal(size=(th,tw)),1.2);T=T*(1+.075*f+.02*g/g.std())[...,None]
    al=np.zeros((th,tw));al[3:-3,3:-3]=1
    # wavy hem
    h=homog([A,B,C,D],[(0,0),(tw,0),(tw,th),(0,th)]);ti=lambda x:np.asarray(Image.fromarray((np.clip(x,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1)).transform((W,H),Image.PERSPECTIVE,tuple(h),Image.BICUBIC)).astype(float)/255
    tt=ti(T);aa=ti(al)
    sh=np.roll(gf(aa,3),(4,4),(0,1))*(1-aa)*.35;im=im*(1-sh[...,None])
    lum=gf(im.mean(2),2.5);ref=np.median(lum[aa>.9]);shade=np.clip(lum/ref,.75,1.12)
    im=im*(1-aa[...,None])+tt*.97*shade[...,None]*aa[...,None]
Image.fromarray((np.clip(im,0,1)*255).astype('uint8')).save(out)

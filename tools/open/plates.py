"""Home pictures for the campaign rows and the closing billboard. Run once from the repo root; needs Pillow.
The billboard face is painted blank here; its words are real text set on top in the page (css .bb, js/open.js)."""
import numpy as np
from PIL import Image, ImageDraw
I = "images/"
def cut(src, out, y, q=80):
    i = Image.open(I + src).convert("RGB"); h = round(i.width * 860 / 1880); t = round((i.height - h) * y)
    i.crop((0, t, i.width, t + h)).resize((1880, 860), Image.LANCZOS).save(I + out, quality=q, method=6)
cut("sc8-station.webp", "open-solidcore.webp", .55); cut("bloom-eye.webp", "open-bloom.webp", .62, 66); cut("fn2-hero.webp", "open-fieldnote.webp", .5)
# billboard: a real daytime photo (Pawel Czerwinski, Unsplash), its sign painted blank and its sky carried on past the edges
S=np.asarray(Image.open(I + 'sc5-board.webp').convert('RGB')).astype(np.float32)
H,W=S.shape[:2]
Q=[(474,642),(1960,136),(2076,940),(389,1368)]
L,U,R=1640,200,0
CW,CH=W+L+R,H+U
# sky model: quadratic fit to real sky pixels
yy,xx=np.mgrid[0:H:8,0:W:8]
m=np.ones(yy.shape,bool)
poly=Image.new('L',(W,H),0);ImageDraw.Draw(poly).polygon([(280,560),(1960,60),(2060,20),(2400,20),(2400,1600),(230,1600)],fill=255)
m&=np.asarray(poly)[::8,::8]==0
def feat(x,y):x=x/2400;y=y/1600;return np.stack([np.ones_like(x),x,y,x*x,x*y,y*y],-1)
A=feat(xx[m].astype(float),yy[m].astype(float));C=np.linalg.lstsq(A,S[::8,::8][m],rcond=None)[0]
print('fit err',np.abs(A@C-S[::8,::8][m]).mean())
Y,X=np.mgrid[0:CH,0:CW].astype(np.float32);X-=L;Y-=U
# past the photo the slope eases off, so the far sky never turns dark
ex=np.where(X<0,-110*(1-np.exp(X/110)),X);ey=np.where(Y<0,-140*(1-np.exp(Y/140)),Y)
sky=(feat(ex,ey)@C).astype(np.float32)+np.random.default_rng(1).normal(0,1.1,(CH,CW,1)).astype(np.float32)
full=sky.copy()
a=np.ones((H,W,1),np.float32);r=np.clip(np.arange(W)/200,0,1);a*=(r*r*(3-2*r))[None,:,None];t=np.clip(np.arange(H)/90,0,1);a*=(t*t*(3-2*t))[:,None,None]
full[U:,L:L+W]=S*a+sky[U:,L:L+W]*(1-a)
full=np.clip(full,0,255)
# blank face in daylight, drawn 3x for clean edges
k=3;f=Image.new('L',(W*k//1,H*k//1),0);ImageDraw.Draw(f).polygon([(x*k,y*k) for x,y in Q],fill=255);fa=np.asarray(f.resize((W,H),Image.LANCZOS)).astype(np.float32)[...,None]/255
gx=np.arange(W)[None,:,None]/W;gy=np.arange(H)[:,None,None]/H
face=np.array([247,247,244],np.float32)*(1-.055*gx-.035*gy)
full[U:,L:L+W]=full[U:,L:L+W]*(1-fa)+face*fa
F=Image.fromarray(full.astype(np.uint8))
s=2400/2900
# page space: x = (photo x + 500) * s, y = (photo y + 92) * s. The picture covers x -900 to 2400 and y 70 to 1370 of it.
box=[-900/s-500+L,70/s-92+U,2400/s-500+L,1370/s-92+U]
F.crop([round(v) for v in box]).resize((2200,867),Image.LANCZOS).save(I+'board-day.webp',quality=86,method=6)
P=[((x+500)*s,(y+92)*s) for x,y in Q];w,h=1700,850
B=[];b=[]
for (u,v),(x,y) in zip([(0,0),(w,0),(w,h),(0,h)],P):
    B+=[[u,v,1,0,0,0,-u*x,-v*x],[0,0,0,u,v,1,-u*y,-v*y]];b+=[x,y]
a,b_,c,d,e,f_,g,hh=np.linalg.solve(np.array(B,float),np.array(b))
print('matrix3d('+','.join(f'{v:.8g}' for v in [a,d,0,g,b_,e,0,hh,0,0,1,0,c,f_,0,1])+')')

# "Plus One": two loungers from the same roof photo, full resolution. crop raw x1250..3250 y3150..5650
import re,sys,numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter as gf
Image.MAX_IMAGE_PIXELS=None
X0,Y0,W,H=1080,2640,2000,2500
raw=Image.open('src7/pool.jpg').convert('RGB').crop((X0,Y0,X0+W,Y0+H));a=np.asarray(raw).astype(float)/255
base=np.asarray(Image.open('pl/w_nosw.png').convert('RGB').crop((X0//2,Y0//2,(X0+W)//2,(Y0+H)//2)).resize((W,H),Image.LANCZOS)).astype(float)/255
nr=gf(((a[...,2]>a[...,:2].mean(2)*.97)&(np.arange(H)[:,None]<1700)).astype(float),3)[...,None];cap=a.copy();cap[...,2]=np.minimum(cap[...,2],cap[...,:2].mean(2)*.94);cap[...,1]=np.minimum(cap[...,1],cap[...,0]*.95);a=a*(1-nr)+cap*nr
yy,xx=np.mgrid[:H,:W];d=np.hypot(xx+X0-1924,yy+Y0-2398)/1312;base=gf(base,(2.2,2.2,0));lv=gf(np.clip((base[...,2]/(base[...,0]+1e-3)-.62)/.12,0,1)*(d>.93),2)[...,None];lb=base@[.35,.5,.15];base=base*(1-lv)+np.clip(lb[...,None]*np.array([1.12,.46,.58]),0,1)*lv;base+=np.random.default_rng(1).normal(size=(H,W,1))*.008
m=gf(np.clip((1.012-d)*200,0,1),1.5)[...,None];a=a*(1-m)+base*m
rg=gf(((d>1.0)&(d<1.05)).astype(float),3)[...,None]*(1-m);lu=a@[.35,.5,.15];a=a*(1-rg)+np.clip(lu[...,None]*np.array([1.06,.98,.93]),0,1)*rg
# same grade as the eye-level shot: warmer, a touch deeper
a=np.clip(a*np.array([1.0,.965,.90]),0,1);Lm=a.mean(2,keepdims=True);a=np.where(m>.5,a,np.clip(a**1.18,0,1))
s=open('s/p4.py').read();i=s.index("for i,q in enumerate(Q):");im=None
sys.argv=['p4','pl/w_st2.png','x','#F6EFE2','#E8416F'];exec(s[:i]);im=a;H,W=im.shape[:2];k=2400/1300*2
body=s[i:s.index("Image.fromarray((np.clip(im,0,1)*255)")].replace("if i in(3,5,6): continue","if i not in(2,3): continue").replace("q=[np.array(p,float)*k for p in q]","q=[np.array(p,float)*k-np.array([X0,Y0]) for p in q]").replace("tw,th=360,900","tw,th=360,900").replace("GaussianBlur(1.1)","GaussianBlur(.8)").replace("(4,4)","(9,9)").replace("gf(aa,3)","gf(aa,6)")
exec(body);Image.fromarray((np.clip(im,0,1)*255).astype('uint8')).save('pl/plus.png')

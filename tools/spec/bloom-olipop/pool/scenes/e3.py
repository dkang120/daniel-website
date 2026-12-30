import sys,numpy as np,bpy
sys.path.insert(0,'/tmp/w/s')
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,map_coordinates
pre,out=sys.argv[1:3]
def rd(p):
    i=bpy.data.images.load(p);i.colorspace_settings.name='Non-Color';w,h=i.size;return np.array(i.pixels[:],dtype=np.float32).reshape(h,w,4)[::-1]
Lf=lambda x:np.where(x<=.04045,x/12.92,((np.clip(x,0,None)+.055)/1.055)**2.4);S=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,1e-9,None)**(1/2.4)-.055)
im=np.asarray(Image.open('pl/eye1.png').convert('RGB')).astype(np.float32)/255;H,W=im.shape[:2];wm=np.load('pl/eye_m.npy')
def fit(a): return np.stack([np.asarray(Image.fromarray(a[...,c]).resize((W,H),Image.LANCZOS)) for c in range(a.shape[2])],-1)
C,T,R,K=[fit(rd(f'{pre}_{x}.png')) for x in 'CTRK']
G=2.828*.98
def col(a): 
    al=np.clip(a[...,3:],1e-3,1);c=Lf(np.clip(a[...,:3]/al,0,1))*G if 0 else Lf(np.clip(a[...,:3],0,1))*G/al;return np.where(c>.8,.8+.2*np.tanh((c-.8)/.5),c)
ob=col(C);ca=np.clip(C[...,3],0,1);ta=np.clip(T[...,3],0,1);bg=Lf(im)
yy,xx=np.mgrid[:H,:W].astype(np.float32)
# submerged part, tinted
rng=np.random.default_rng(1);dx=gf(rng.normal(size=(H,W)),(5,24));dx=np.load('pl/eye_sh.npy')
wp=lambda a:map_coordinates(a,[yy+2,xx+dx],order=1,mode='nearest')
sub=gf(np.clip(wp(ca)-ta,0,1),1.5)*wm;cu=np.stack([wp(ob[...,i]) for i in range(3)],-1)
bg=bg*(1-.28*sub[...,None])+.28*sub[...,None]*(np.clip(cu,0,1)*.7+.12)*np.array([.95,.10,.20])
# reflection, stronger toward the far side
k=np.clip(K[...,0]/max(K[...,0].max(),1e-3),0,1);dep=np.clip((yy/H-.61)/.39,0,1);f=(.90-.34*dep)*k*wm*(1-ta)
rc=Lf(np.clip(R[...,:3],0,1))*G;rc=rc*np.array([.88,.34,.42])+np.array([.13,.005,.025])
sw=lambda q:map_coordinates(q,[yy+dx*.5*(1-ta),xx+dx*(1-ta)],order=1,mode='nearest')
f=gf(sw(f),2.2);rc=np.stack([sw(rc[...,i]) for i in range(3)],-1);bg=bg*(1-f[...,None])+rc*f[...,None]
# waterline: thin dark contact and a bright meniscus
top=ta>.5;line=np.clip(gf(ta,2.2)-ta,0,1)*wm;below=np.clip(np.roll(gf(ta,3),5,0)-ta,0,1)*wm
bg=bg*(1-.85*below[...,None]);men=np.clip(np.roll(gf(ta,2.0),9,0)-np.roll(gf(ta,2.0),6,0),0,1)*wm*(1-ta);bg=bg+men[...,None]*np.array([.10,.04,.05])
o=S(np.clip(ob*ta[...,None]+bg*(1-ta[...,None]),0,1))
g=np.random.default_rng(2).normal(size=(H,W,1))*.006;o=o+g
Image.fromarray((np.clip(o,0,1)*255).astype('uint8')).save(out)

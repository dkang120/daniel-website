import sys,numpy as np,bpy
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,map_coordinates
pre,plate,out,sc=sys.argv[1:5]
def rd(p):
    i=bpy.data.images.load(p);i.colorspace_settings.name='Non-Color';w,h=i.size;return np.array(i.pixels[:],dtype=np.float32).reshape(h,w,4)[::-1]
Lf=lambda x:np.where(x<=.04045,x/12.92,((np.clip(x,0,None)+.055)/1.055)**2.4);S=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,1e-9,None)**(1/2.4)-.055)
im=np.asarray(Image.open(plate).convert('RGB')).astype(np.float32)/255;H,W=im.shape[:2]
fit=lambda a:np.stack([np.asarray(Image.fromarray(a[...,c]).resize((W,H),Image.LANCZOS)) for c in range(a.shape[2])],-1)
A,B,C,M0,T=[fit(rd(f'{pre}_{x}.png')) for x in 'ABCMT'];G=2.828;M0=np.clip(M0[...,3],0,1);T=np.clip(T[...,3],0,1)
wm=np.ones((H,W)) if sc!='hat' else np.asarray(Image.open('pl/hat_m.png').resize((W,H)))/255.
kn=lambda c:np.where(c>.8,.8+.2*np.tanh((c-.8)/.5),c)
a,b=Lf(A[...,:3])*G,Lf(B[...,:3])*G;ra=np.clip(a.mean(2)/np.clip(b.mean(2),.004,None),0,1.02);free=(M0<.01);ra=ra/np.percentile(ra[free],60)
w=free.astype(float);rf=gf(ra*w,3)/np.clip(gf(w,3),1e-3,None);ra=np.where(free,ra,np.where(gf(w,3)>.002,rf,.6));ra=np.clip(ra,.12,1.02)
yy,xx=np.mgrid[:H,:W].astype(np.float32);rng=np.random.default_rng(3);s0=5 if sc=='hat' else 16
f=lambda s:(lambda z:z/z.std())(gf(rng.normal(size=(H,W)),s));dx,dy=f(s0)*s0*.32,f(s0)*s0*.32;off=5 if sc=='hat' else 9
wp=lambda q:map_coordinates(q,[yy-off*.6+dy,xx-off+dx],order=1,mode='nearest')
rw=map_coordinates(ra,[yy+dy*1.5,xx+dx*1.5],order=1,mode='nearest');ra=np.where(M0>.02,ra,ra*(1-wm)+rw*wm)   # shadow edges break on the ripples
bg=Lf(im)*np.stack([ra**.80,ra**1.12,ra**1.05],-1)
al=np.clip(C[...,3:],1e-3,1);cu=kn(Lf(np.clip(C[...,:3],0,1))*G/al);sub=gf(np.clip(wp(M0)-T,0,1),1.8)*wm;cw=np.stack([wp(cu[...,i]) for i in range(3)],-1)
bg=bg*(1-(.60 if sc not in('post','wide','trio') else .42)*sub[...,None])+(.60 if sc not in('post','wide','trio') else .42)*sub[...,None]*(np.clip(cw,0,1)*.75+.10)*np.array([.98,.20,.32])
u=1.0 if sc=='hat' else 2.4
dk=np.clip(gf(T,2.2*u)-T,0,1)*wm;bg=bg*(1-.75*dk[...,None]);rg=np.clip(gf(T,7*u)-gf(T,4.2*u),0,1)*(1-T)*wm*(.4+.9*np.clip(f(s0*2)*.5+.5,0,1));bg=bg+rg[...,None]*np.array([.75,.45,.5])*ra[...,None]
ob=kn(a*(1.02 if sc!='hat' else 1.12))
if sc in('post','wide','trio'):   # light off the water plays across the can
    ph=Lf(im).mean(2);cz=np.clip(np.roll(ph,(420,-260),(0,1))-.30,0,1);cz=gf(cz,3)*np.clip(1-T*0,0,1);ob=ob*(1.22+cz[...,None]*np.array([.75,.60,.62]))
if sc=='hat': ob=np.stack([gf(ob[...,i],.8) for i in range(3)],-1);T=gf(T,.8)
o=S(np.clip(ob*T[...,None]+bg*(1-T[...,None]),0,1))+rng.normal(size=(H,W,1))*.008
Image.fromarray((np.clip(o,0,1)*255).astype('uint8')).save(out)
if sc in('post','wide','trio'): Image.fromarray(np.dstack([(np.clip(o,0,1)*255),T*255]).astype('uint8')).save(pre.replace('r/','pl/')+'_cut.png')

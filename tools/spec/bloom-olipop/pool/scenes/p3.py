import sys,numpy as np,bpy
from PIL import Image,ImageFilter
pre,out,F=sys.argv[1:4]
def rd(p):
    i=bpy.data.images.load(p);i.colorspace_settings.name='Non-Color';w,h=i.size;a=np.array(i.pixels[:],dtype=np.float32).reshape(h,w,4)[::-1];return a
L=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4);S=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,1e-9,None)**(1/2.4)-.055)
A,B,M0,M,Cc=rd(pre+'_A.png'),rd(pre+'_B.png'),rd(pre+'_M.png')[...,3],rd(pre+'_T.png')[...,3],rd(pre+'_C.png')
A,B=L(A[...,:3])*2.828,L(B[...,:3])*2.828
n=A.shape[0];cx,cy,R=962.,1199.,656.;rad=1.75;k=2*rad*R/n       # photo px per render px
x0=cx+(.15-rad)*R;y0=cy-(.15+rad)*R
im=Image.open(sys.argv[4]).convert('RGB');W,H=im.size
def up(a,mode='F',fill=0):
    a=Image.fromarray(a.astype(np.float32));return np.asarray(a.transform((W,H),Image.AFFINE,(1/k,0,-x0/k,0,1/k,-y0/k),Image.BICUBIC,fillcolor=fill))
gain=1/np.median((B/np.clip(B.max(),1e-3,None))[n//2]) if 0 else 1
lb,la=B.mean(2),A.mean(2);ph=L(np.asarray(im)/255.)
ratio=np.clip(la/np.clip(lb,.004,None),0,1.02);ratio[(M>.02)|(M0>.02)]=np.nan
# fill under objects by leaving value 1 (hidden anyway), feather edge from neighbours
r2=np.nan_to_num(ratio,nan=1.);w=(~np.isnan(ratio)).astype(float)
from scipy.ndimage import gaussian_filter
gf0=gaussian_filter
bl=lambda a,s:gaussian_filter(a.astype(np.float32),s)
f=bl(r2*w,2)/np.clip(bl(w,2),1e-3,None);ratio=np.where(w>0,ratio,np.where(bl(w,2)>.002,f,1))
ratio=ratio/np.percentile(ratio[M0<.01],60);print('norm')
Rt=np.clip(up(ratio,fill=1.),0,1.02);Mk=np.clip(up(M),0,1)
yy,xx=np.mgrid[:H,:W];d=np.hypot(xx-cx,yy-cy)/R;inp=np.clip((1-d)*R/3,0,1)
# fizz: soft white bubbles gathering against the ice, cherries and the rim
rng=np.random.default_rng(4);near=bl(Mk,9)*(1-Mk);fz=np.zeros((H*2//2,W));
dens=np.clip(near*1.5,0,1)**1.5*inp+np.exp(-((1-d)/.018)**2)*.5*(d<.995)+.0015*(d<.98)
cl=bl(rng.normal(size=(H//24+1,W//24+1)),1.0);cl=np.asarray(Image.fromarray(cl.astype(np.float32)).resize((W,H),Image.BICUBIC));cl=np.clip(.5+cl*2.6,0,1.6)
dens*=cl
for size,pr in((.9,.020),(1.8,.016),(3.2,.0060),(5.5,.0016)):
    pts=(rng.random((H,W))<pr*dens).astype(np.float32)
    ys,xs=np.where(pts)
    for y,x in zip(ys,xs):
        s=size*rng.uniform(.7,1.3);q=int(s+2);
        if y<q or x<q or y>=H-q or x>=W-q: continue
        gy,gx=np.mgrid[-q:q+1,-q:q+1];r=np.hypot(gx,gy);ring=np.clip(s-r+.6,0,1)*(.30+.55*np.clip(r/s,0,1)**3)
        fz[y-q:y+q+1,x-q:x+q+1]=np.maximum(fz[y-q:y+q+1,x-q:x+q+1],ring*rng.uniform(.5,1))
# parts under the surface: tinted, softened, bent by the ripples
Cl=L(np.clip(Cc[...,:3],0,1))*2.828
sub=np.clip(up(M0)-Mk,0,1);from scipy.ndimage import map_coordinates
dx=gf0(rng.normal(size=(H,W)),9);dx=dx/dx.std()*4.0;dy=gf0(rng.normal(size=(H,W)),9);dy=dy/dy.std()*3.0
wp=lambda a:map_coordinates(a,[yy+dy+3,xx+dx+4],order=1,mode='nearest')
sub=bl(wp(sub),1.6);Cu=np.stack([wp(up(Cl[...,c])) for c in range(3)],-1)
Rt=np.clip(Rt,0,1.02)**.78
rr=np.load('pl/ripple.npy');ggy,ggx=np.gradient(bl(rr,3));Rw=map_coordinates(Rt,[yy+ggy/ggy.std()*3,xx+ggx/ggx.std()*3],order=1,mode='nearest');Rt=Rt*(1-inp)+Rw*inp
shadowtint=np.stack([Rt**.82,Rt**1.12,Rt**1.0],-1)
bg=ph*shadowtint;wt=np.array([.92,.12,.24]);bg=bg*(1-.80*sub[...,None])+.80*sub[...,None]*(np.clip(Cu,0,1)*.65+.35)*wt*1.0;edge=np.clip(bl(Mk,2.5)-Mk,0,1)*inp;bg=bg*(1-.55*edge[...,None]);dist=bl(Mk,11);wob=np.clip(.5+rr*.35,0,1);ring=(np.clip(bl(Mk,7)-bl(Mk,4.5),0,1)*.6+.10*np.clip(np.sin(dist*34),0,1)*(dist>.02)*(dist<.42))*(1-Mk)*inp*wob;bg=bg+ring[...,None]*np.array([1.2,.7,.8])*np.clip(Rt,0,1)[...,None];bg=bg*(1-fz[...,None]*.8)+np.array([1,.84,.88])*fz[...,None]*.8*np.clip(Rt+.15,0,1)[...,None]
ob=np.stack([up(A[...,c]) for c in range(3)],-1)
ob=np.where(ob>.8,.8+.2*np.tanh((ob-.8)/.4),ob)
o=ob*Mk[...,None]+bg*(1-Mk[...,None]);o=S(np.clip(o,0,1))
im2=Image.fromarray((o*255).astype('uint8'));im2.save(out)

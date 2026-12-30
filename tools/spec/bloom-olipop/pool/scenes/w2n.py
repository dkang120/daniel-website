# overhead water: sunlit ripples lifted from a real drone photo of a pool (7294660), plus a real swimmer (26976846)
import numpy as np,sys
sys.path.insert(0,'/tmp/w/s');from w1 import *
from scipy.ndimage import map_coordinates
base=np.asarray(Image.open('/tmp/w/pl/w_st.png').convert('RGB')).astype(float)/255;H,W=base.shape[:2]
cx,cy,R=962.,1199.,656.;yy,xx=np.mgrid[:H,:W];d=np.hypot(xx-cx,yy-cy)/R
k=3688/1400;src=Image.open('/tmp/w/pl/F/7294660.jpg').convert('RGB')
y0=892-788;box=[int(v*k) for v in(468,y0,898,y0+342)];a=np.asarray(src.crop(box)).astype(float)/255;L=a@[.25,.6,.15]
for ly in(940,1033,1127,1220):
    c=(ly-892)*k;h=17*k/1.3;ys=np.arange(L.shape[0]);m=np.clip((h+8-np.abs(ys-c))/8,0,1)[:,None]
    sh=int(44*k)*(1 if ly<1200 else -1);L=L*(1-m)+np.roll(L,-sh,0)*m
hp=L-gf(L,40);hp/=hp.std()
rng0=np.random.default_rng(8);D=int(2*R)+30;f=np.asarray(Image.fromarray(hp.astype(np.float32)).resize((int(D*hp.shape[1]/hp.shape[0]),D),Image.BICUBIC))[:, :D]
f=np.rot90(f)      # sun glitter runs the other way here
F=np.zeros((H,W));Y,X=int(cy-D/2),int(cx-D/2);F[Y:Y+D,X:X+D]=f[:D,:D];f=F
lo_=gf(rng0.normal(size=(H,W)),70);lo_=np.clip(.72+.42*lo_/lo_.std(),.15,1.35);f=f*lo_
np.save('/tmp/w/pl/ripple.npy',f.astype(np.float32))
m=np.clip((1.0-d)*R/3,0,1);sat=base[...,0]-base[...,1]
rail=gf(((base.max(2)-base.min(2)<.16)&(d<.99)).astype(float),1.0)
shade=np.clip(gf(base@[.25,.6,.15],25)/.42,.55,1.15)     # keep the wall and palm shade
up_=np.clip(f-.15,0,3.2)*.20*shade;dn=np.clip(-f,0,1.6)*.10
g=gf(f,2.5);gy,gx=np.gradient(g);z=1.5/np.std(gx);fade=np.clip((1-d)/.03,0,1)
b=np.stack([map_coordinates(base[...,c],[yy+gy*z*fade,xx+gx*z*fade],order=1,mode='nearest') for c in range(3)],-1)
o=b+(np.array([1,.86,.90])-b)*np.clip(up_,0,.85)[...,None];o=o*(1-dn[...,None]*np.array([.5,1.5,1.2]))
# depth: shallow by the steps, deep on the far side
dp=np.clip(((xx-cx)*.62-(yy-cy)*.78)/R*.5+.5,0,1)[...,None];o=o*(np.array([.86,.62,.80])*(1-dp)+np.array([1.03,1.18,1.06])*dp)
o=o*m[...,None]+base*(1-m[...,None])
Image.fromarray((np.clip(o,0,1)*255).astype('uint8')).save('/tmp/w/pl/w_nosw.png')

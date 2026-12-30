import sys;sys.path.insert(0,'/tmp/w/s');from w1 import *
from scipy.ndimage import label,binary_opening
# guest at the edge
a=np.asarray(Image.open('/tmp/w/pl/F/11208389.jpg').convert('RGB').resize((3000,2000),Image.LANCZOS)).astype(float)/255
H,W=a.shape[:2];r,g,b=a[...,0],a[...,1],a[...,2]
m=np.clip((b-r-.16)/.12,0,1)
# keep only the big connected water body
lb,n=label(m>.5);sz=np.bincount(lb.ravel());sz[0]=0;big=np.isin(lb,np.where(sz>4000)[0]);m=gf(m*gf(big.astype(float),1.5).clip(0,1),1.0)
Image.fromarray((m*255).astype('uint8')).save('/tmp/w/pl/hat_m.png')
b_=a.copy();near=np.clip(gf(m,22)*3,0,1)[...,None];cap=np.minimum(b_[...,2],(b_[...,0]*.55+b_[...,1]*.45)*.96);b_[...,2]=b_[...,2]*(1-near[...,0])+cap*near[...,0]
conf=(gf(m,2.5)>.97).astype(float);m=gf(np.clip((gf(m,4)-.10)/.30,0,1),1.3)
near=np.clip(gf(m,30)*3,0,1);lu=b_@[.3,.55,.15];cold=np.clip((lu*1.12-b_[...,0])/(lu*.14+1e-3),0,1)*near*(np.arange(H)[:,None]>850)*(np.arange(W)[None]<1300);skin_=np.stack([lu*1.42,lu*.80,lu*.80],-1);b_=b_*(1-cold[...,None])+skin_*cold[...,None]
# stone and hat had a violet cast: neutralise to warm daylight
c=b_*np.array([1.03,1.02,.88]);L=(a@[.25,.6,.15])[m>.8];lo,hi=np.percentile(L,[.3,99.8]);md=(np.median(L)-lo)/(hi-lo)
o=pink(c,np.zeros_like(m),0,1);La=a@[.25,.6,.15];Lw=gf(La*conf,9)/np.clip(gf(conf,9),1e-3,None);cf=gf(conf,1.2);far=gf(conf,9)>.01;La2=np.where(far,La*cf+Lw*(1-cf),La);a2=np.repeat(La2[...,None],3,2);P=pink(a2,np.ones_like(m),lo,hi,np.log(.50)/np.log(md));o=c*(1-m[...,None])+P*m[...,None]
Image.fromarray((o.clip(0,1)*255).astype('uint8')).save('/tmp/w/pl/hat.png')

# macro water
a=np.asarray(Image.open('/tmp/w/pl/F/1426718.jpg').convert('RGB').resize((2400,1800),Image.LANCZOS)).astype(float)/255
L=a@[.25,.6,.15];lo,hi=np.percentile(L,[.2,99.9]);md=(np.median(L)-lo)/(hi-lo)
Image.fromarray((pink(a,np.ones(L.shape),lo,hi,np.log(.43)/np.log(md)).clip(0,1)*255).astype('uint8')).save('/tmp/w/pl/mac.png')

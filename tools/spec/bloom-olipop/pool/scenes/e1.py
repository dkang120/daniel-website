# eye level: pink water with the hotel's own reflections kept
import sys;sys.path.insert(0,'/tmp/w/s');from w1 import *
from PIL import ImageDraw
im=Image.open('/tmp/w/pl/eye0.png').convert('RGB');a=np.asarray(im).astype(float)/255;H,W=a.shape[:2]
S=2;M=Image.new('L',(W*S,H*S),0);d=ImageDraw.Draw(M)
P=[(0,1552),(500,1463),(1000,1370),(1500,1286),(1868,1274),(1872,1252),(2214,1250),(2216,1229),(2720,1223),(2900,1240),(3000,1234),(3000,1449),(2586,1478),(2566,1512),(2582,1640),(2600,1770),(2618,2001),(0,2001)]
d.polygon([(x*S,y*S) for x,y in P],fill=255)
for pl,w in(([(985,560),(985,385),(1000,322),(1058,244),(1108,218),(1160,214),(1208,238),(1238,280)],21),([(992,470),(990,395),(1035,325),(1090,270),(1130,252),(1180,250),(1225,275)],22),([(86,20),(88,150)],8),([(134,20),(138,150)],8),([(84,14),(92,4),(97,140)],6)):
    d.line([((x+1500)*S,(y+1200)*S) for x,y in pl],fill=0,width=w*S,joint='curve')
m=gf(np.asarray(M.resize((W,H),Image.LANCZOS)).astype(float)/255,.9)
L=(a@[.25,.6,.15]);v=L[m>.9];lo,hi=np.percentile(v,[.5,99.8]);md=(np.median(v)-lo)/(hi-lo)
R=((0,(120,4,36)),(.25,(186,16,62)),(.50,(232,52,100)),(.72,(248,124,152)),(.9,(255,206,206)),(1,(255,238,230)))
p=pink(a,np.ones_like(m),lo,hi,np.log(.40)/np.log(md),R)
# keep the real colour in the bright reflections, deepen toward the camera, and let the surface move
from scipy.ndimage import map_coordinates
hl=np.clip((L-.50)/.22,0,1)[...,None]*.42;p=p*(1-hl)+np.clip(a*np.array([1.22,.90,.86]),0,1)*hl
yy,xx=np.mgrid[:H,:W].astype(float);dep=np.clip((yy/H-.61)/.39,0,1)[...,None];p=p*(np.array([1.02,1.25,1.12])*(1-dep)+np.array([.86,.55,.72])*dep)
rng=np.random.default_rng(6);n1=gf(rng.normal(size=(H,W)),(3,20));n1/=n1.std();n2=gf(rng.normal(size=(H,W)),(8,55));n2/=n2.std();amp=(1.2+8*dep[...,0])
sh=(n1*.6+n2)*amp;np.save('/tmp/w/pl/eye_sh.npy',sh.astype(np.float32))
me=lambda q:np.stack([map_coordinates(q[...,c],[yy+sh*.55*m,xx+sh*m],order=1,mode='nearest') for c in range(3)],-1)
p=me(p*m[...,None]+a*(1-m[...,None])*0+ (1-m[...,None])*np.array([.80,.16,.32])) ;gl=np.clip(n1*.5+n2*.6-.9,0,2)*(.03+.05*dep[...,0]);p=p+gl[...,None]*np.array([.9,.55,.62])
# rails: no teal left
sat=a.max(2)-a.min(2);tl=np.clip((np.minimum(a[...,1],a[...,2])-a[...,0])/.05,0,1)*(1-m)*(yy>1380)*(xx>2380)*(xx<2860);g_=a.mean(2,keepdims=True)*np.array([1.06,.94,.95]);a=a*(1-tl[...,None])+g_*tl[...,None]
p=np.clip(p*np.array([1.10,1.22,1.16])+np.array([.02,.02,.02]),0,1)      # same pink as the view from above
s_=(a.max(2)-a.min(2))/(a.max(2)+1e-3);pv=gf((np.clip((.32-s_)/.12,0,1)*np.clip((a.mean(2)-.35)/.15,0,1)*np.clip((yy-1200)/60,0,1)),2)[...,None]*(1-m[...,None]);a=a*(1-pv)+np.clip(a*np.array([1.13,.97,.88]),0,1)*pv      # peach stone
a=np.clip(a*np.array([1.05,1.0,.94]),0,1)**.94
o=a*(1-m[...,None])+p*m[...,None];o=.5+(o-.5)*.95
np.save('/tmp/w/pl/eye_m.npy',m.astype(np.float32))
Image.fromarray((o.clip(0,1)*255).astype('uint8')).save('/tmp/w/pl/eye1.png')

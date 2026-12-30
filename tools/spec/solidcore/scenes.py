import cv2,numpy as np
A='/tmp/a/';rd=lambda f:cv2.imread(f).astype(np.float32)/255
rng=np.random.default_rng(1)
def put(sc,art,q,gain=1,lift=0,blur=0,noise=.012,mask=None,ss=1):
    H,W=sc.shape[:2]; h,w=art.shape[:2]
    # pre-shrink for clean minification
    tw=max(np.hypot(*(np.subtract(q[1],q[0]))),np.hypot(*(np.subtract(q[2],q[3])))); k=tw/w
    if k<1: art=cv2.resize(art,None,fx=k*1.15,fy=k*1.15,interpolation=cv2.INTER_AREA); h,w=art.shape[:2]
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(q))
    a=cv2.warpPerspective(art,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,1)
    if blur:a=cv2.GaussianBlur(a,(0,0),blur)
    m=np.zeros((H*2,W*2),np.uint8); cv2.fillConvexPoly(m,(np.float32(q)*2).astype(np.int32),255,cv2.LINE_AA); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    if mask is not None:m=m*(1-mask)
    a=a*gain+lift; a+=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.7)[...,None]*noise
    return sc*(1-m[...,None])+a*m[...,None],m
def out(n,s): cv2.imwrite(A+n+'.png',(s.clip(0,1)*255).astype(np.uint8))
# roof: dawn, the sign's own lamps on. Light falls in pools from each lamp and dies towards the top.
s=rd('/tmp/w/roof.jpg'); s=np.clip(s,0,1)**1.5*np.array([.80,.72,.66],np.float32)
b=rd(A+'o_board.png'); h,w=b.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=xx/w; v=yy/h
q=[(939,838),(2547,346),(2568,1337),(927,1760)]; lamps=[(945,1838),(1178,1778),(1425,1712),(1702,1640),(1958,1572),(2226,1500)]
pool=np.zeros_like(u)
for lx,ly in lamps:
    c=(lx+12-927)/(2568-927); pool+=np.exp(-((u-c)/(.075+.13*(1-v)))**2)*np.exp(-((1.02-v)/.62)**2)*(.42+.58*v)
pool=np.clip(pool,0,1.6)
panel=np.ones_like(u)
for k in range(1,14): panel-=.05*np.exp(-((xx-w*k/14)/2.4)**2)
panel+=cv2.resize(rng.normal(0,.035,(4,30)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
lit=(np.array([.72,.67,.64],np.float32)+pool[...,None]*np.array([.26,.31,.35],np.float32))*panel[...,None]
b=b*lit+np.array([.075,.060,.036],np.float32)*(1-.35*v)[...,None]+pool[...,None]*np.array([.020,.028,.036],np.float32)
s,m=put(s,b,q,blur=1.25,noise=.011)
# lamp heads and a little spill on the ledge
for lx,ly in lamps:
    Y,X=np.mgrid[ly-160:ly+120,lx-200:lx+200].astype(np.float32); r=np.hypot((X-lx-10)/1.5,Y-ly+8)
    g=np.exp(-(r/9)**2)*.95+np.exp(-(r/42)**2)*.20
    s[ly-160:ly+120,lx-200:lx+200]+=g[...,None]*np.array([.66,.86,1.],np.float32)
s=cv2.GaussianBlur(s,(0,0),.5)+rng.normal(0,.006,s.shape[:2]).astype(np.float32)[...,None]
out('s_roof',s)
# station
s=rd('/tmp/w/p36828302.jpg'); H,W=s.shape[:2]
man=np.zeros((H,W),np.float32); mm=cv2.imread(A+'man.png',0).astype(np.float32)/255; man[700:1340,1400:1980]=mm
s2=s.copy()
s2,m1=put(s2,rd(A+'o_lb.png'),[(1374,811),(2012,805),(2012,1062),(1374,1064)],gain=.95,blur=.8,noise=.02,mask=man)
# take the green spill off, add blue
s2,m2=put(s2,rd(A+'o_legs.png'),[(674,507),(1099,509),(1097,1263),(671,1263)],gain=1.08,lift=.012,blur=.7,noise=.016)
em=s2*(m1+m2)[...,None]
gl=cv2.GaussianBlur(em,(0,0),40)*.30+cv2.GaussianBlur(em,(0,0),130)*.30
s2+=gl*(1-(m1+m2)[...,None]*.85)
out('s_station',s2)
# dundas: paper behind scratched plastic, lit by the platform tubes from above
s=rd('/tmp/w/p10573965.jpg')
for i,q in enumerate([[(518,618),(884,618),(884,1156),(518,1156)],[(920,612),(1301,612),(1301,1166),(920,1166)],[(1326,612),(1706,612),(1706,1166),(1326,1166)]]):
    b=rd(A+f'o_t{i+1}.png'); h,w=b.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); v=yy/h; u=xx/w
    lit=(.76-.20*v+.03*np.sin(u*5+i))[...,None]*np.array([.93,.99,.97],np.float32)
    wav=cv2.resize(rng.normal(0,.045,(9,5)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    b=b*lit*(1+wav)[...,None]
    sheen=np.exp(-((v-.045-.02*u)/.022)**2)*.13+np.exp(-((u*.55+v-[.62,.95,.8][i])/.13)**2)*.045
    b+=np.array([.066,.047,.042],np.float32)+sheen[...,None]*np.array([.9,1,.95],np.float32)
    ed=np.minimum(np.minimum(u,1-u)*w,np.minimum(v,1-v)*h); b*=(1-.55*np.exp(-ed/16))[...,None]
    s,m=put(s,b,q,blur=1.35,noise=.024)
out('s_dundas',s)

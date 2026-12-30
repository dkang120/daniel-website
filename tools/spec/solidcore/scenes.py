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
# roof
s=rd('/tmp/w/roof.jpg'); g=s.copy(); s=np.clip(s,0,1)**1.35*.92
b=rd(A+'o_board.png'); h,w=b.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); sh=1.04-.16*yy/h-.06*xx/w
for k in range(1,14): sh-=.035*np.exp(-((xx-w*k/14)/2.2)**2)
sh+=cv2.resize(rng.normal(0,.05,(5,42)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
b=b*sh[...,None]+.012*(1-yy/h)[...,None]
s,m=put(s,b,[(939,838),(2547,346),(2568,1337),(927,1760)],gain=np.array([.93,.91,.90],np.float32),lift=np.array([.030,.024,.018],np.float32),blur=.9)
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
# dundas
s=rd('/tmp/w/p10573965.jpg'); em=np.zeros_like(s); mt=0
for i,q in enumerate([[(518,618),(884,618),(884,1156),(518,1156)],[(920,612),(1301,612),(1301,1166),(920,1166)],[(1326,612),(1706,612),(1706,1166),(1326,1166)]]):
    s,m=put(s,rd(A+f'o_t{i+1}.png'),q,gain=.86,lift=.01,blur=.7,noise=.014); em+=s*m[...,None]; mt=mt+m
s+=(cv2.GaussianBlur(em,(0,0),60)*.25)*(1-mt[...,None]*.9)
out('s_dundas',s)

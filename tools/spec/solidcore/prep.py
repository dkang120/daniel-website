# Cutouts and brand-blue tops. python3 prep.py <photo folder> <out folder>
import sys
import cv2,numpy as np
H,O=[a.rstrip('/')+'/' for a in sys.argv[1:3]]
rd=lambda n:cv2.imread(H+n+'-m.jpg')
def blue(im,m,lift=1.0):  # recolour a garment to brand blue, keeping its folds
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(float)/255
    k=g/max(1e-3,np.percentile(g[m>.5],90))*lift
    b=np.stack([np.clip(255*k,0,255),np.clip(108*k,0,255),np.clip(3*k+20*np.clip(k-1,0,1),0,255)],2)
    return (im*(1-m[...,None])+b*m[...,None])
soft=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)
# torso: pink top
t=rd('torso');h=cv2.cvtColor(t,cv2.COLOR_BGR2HSV);L=cv2.cvtColor(t,cv2.COLOR_BGR2LAB).astype(int)
box=np.zeros(t.shape[:2],np.uint8);cv2.fillPoly(box,[np.array([[900,860],[1130,850],[1500,1000],[1540,1650],[720,1640],[700,1250],[830,1050]])],1)
pink=((h[...,0]>150)&(h[...,1]>70)).astype(np.uint8)&box
pink=cv2.morphologyEx(pink,cv2.MORPH_OPEN,np.ones((3,3)));pink=cv2.morphologyEx(pink,cv2.MORPH_CLOSE,np.ones((17,17)))
n,lab,st,_=cv2.connectedComponentsWithStats(pink);pink=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
cv2.imwrite(O+'torso.jpg',blue(t,soft(pink,1.5),1.1),[1,95])
a=cv2.imread(H+'torso-mask.png',0);a=(np.clip((a/255.-.45)/.5,0,1)*255).astype(np.uint8);cv2.imwrite(O+'torso.png',np.dstack([cv2.imread(O+'torso.jpg'),a]))
# bend: orange top, concrete mask
t=rd('bend');h=cv2.cvtColor(t,cv2.COLOR_BGR2HSV);H0,W0=t.shape[:2];print(t.shape)
org=(((h[...,0]<13)|(h[...,0]>165))&(h[...,1]>120)).astype(np.uint8)
bx=np.zeros_like(org);cv2.fillPoly(bx,[np.array([[905,300],[1215,305],[1920,700],[1920,790],[1800,1180],[1500,1010],[1100,850],[1000,1160],[1170,1390],[670,1190],[700,960]])],1);org&=bx
band=np.array([[425,42],[600,60],[780,62],[835,58],[845,72],[790,78],[750,130],[725,265],[690,310],[640,450],[600,640],[575,770],[568,850],[535,960],[512,1120],[510,1260],[545,1420],[600,1530],[680,1610],[760,1655],[640,1590],[480,1505],[400,1470],[355,1443],[290,1440],[255,1412],[130,1365],[65,1340],[75,1240],[130,1100],[215,880],[290,680],[340,490],[385,340],[415,150]])/1.5+[640,280]
ends=((h[...,0]<15)&(h[...,1]>95)&(h[...,2]<150)).astype(np.uint8);e=np.zeros_like(org);e[690:790,1780:1930]=1;e[1000:1180,1745:1800]=1;org|=ends&e
org=cv2.morphologyEx(org,cv2.MORPH_OPEN,np.ones((5,5)));org=cv2.morphologyEx(org,cv2.MORPH_CLOSE,np.ones((13,13)))
n,lab,st,_=cv2.connectedComponentsWithStats(org);org=np.isin(lab,[i for i in range(1,n) if st[i,4]>3000]).astype(np.uint8)
cv2.fillPoly(org,[band.round().astype(int)],1);b=blue(t,soft(org,1.5),1.05);cv2.imwrite(O+'bend.jpg',b,[1,95])
gc=np.full((H0,W0),cv2.GC_PR_BGD,np.uint8);L=cv2.cvtColor(t,cv2.COLOR_BGR2LAB).astype(int)
gc[(L[...,1]>133)|(L[...,0]<70)]=cv2.GC_PR_FGD
gc[(L[...,1]<129)&(L[...,2]<136)&(L[...,0]>120)]=cv2.GC_BGD
s=.5;q=cv2.resize(t,None,fx=s,fy=s);g=cv2.resize(gc,(q.shape[1],q.shape[0]),interpolation=0)
cv2.grabCut(q,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
m=((g==1)|(g==3)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7)));n,lab,st,_=cv2.connectedComponentsWithStats(m);m=np.isin(lab,[i for i in range(1,n) if st[i,4]>20000]).astype(np.uint8)
inv=1-m;n,lab,st,_=cv2.connectedComponentsWithStats(inv);m[np.isin(lab,[i for i in range(1,n) if st[i,4]<6000])]=1
m=(soft(cv2.resize(m*255,(W0,H0),interpolation=cv2.INTER_CUBIC),2.2)).clip(0,255).astype(np.uint8)
cv2.imwrite(O+'bend.png',np.dstack([b.clip(0,255).astype(np.uint8),m]))
# arms
t=rd('arms');cv2.imwrite(O+'arms.jpg',t,[1,95]);cv2.imwrite(O+'arms.png',np.dstack([t,cv2.imread(H+'arms-mask.png',0)]))
cv2.imwrite(O+'back.jpg',rd('back'),[1,95]);cv2.imwrite(O+'back2.jpg',rd('back2'),[1,95])
# sweat: the photo's green backlight becomes brand blue
t=cv2.imread(H+'sweat.jpg').astype(float);B=np.array([255,108,3.])
L=np.clip((t@np.array([.2,.5,.3])/255-.015)/.93,0,1)
hi=np.clip((L-.5)/.56,0,1)[...,None]**1.1
cv2.imwrite(O+'sweat.jpg',np.clip(B*np.clip(L/.5,0,1)[...,None]**1.05*(1-hi)+np.array([255,250,244.])*hi,0,255).astype(np.uint8),[1,94])
# arm: quieter skin, bluer black, and the waist painted out of the bottom corner
t=cv2.imread(H+'arm.jpg').astype(float);a=cv2.imread(H+'arm-mask.png',0)
w=soft((np.indices(t.shape[:2])[0]>2720).astype(np.uint8),50)[...,None];t=t*(1-w)+np.array([26,22,23.])*w
a=(a*(1-w[...,0])).astype(np.uint8)
g=t.mean(2,keepdims=True);x=(g+(t-g)*.72)*np.array([1.1,1.0,.97]);x=255*np.clip(x/255,0,1)**1.08+np.clip(1-g/70,0,1)*np.array([20,7,0])
x=np.clip(x+np.random.default_rng(3).normal(0,1.5,t.shape[:2])[...,None],0,255).astype(np.uint8)
cv2.imwrite(O+'arm.jpg',x,[1,94]);cv2.imwrite(O+'arm.png',np.dstack([x,(np.clip((a/255.-.45)/.45,0,1)*255).astype(np.uint8)]))

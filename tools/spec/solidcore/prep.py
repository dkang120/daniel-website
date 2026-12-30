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
# arms
t=rd('arms');cv2.imwrite(O+'arms.jpg',t,[1,95]);cv2.imwrite(O+'arms.png',np.dstack([t,cv2.imread(H+'arms-mask.png',0)]))
cv2.imwrite(O+'back.jpg',rd('back'),[1,95]);cv2.imwrite(O+'back2.jpg',rd('back2'),[1,95])
B=np.array([255,108,3.])
# calf: black and white legs on a wall painted brand blue; lower legs darkened under the type
t=cv2.imread(H+'calf.jpg').astype(float);a=np.clip((cv2.imread(H+'calf-mask.png',0)/255.-.4)/.5,0,1)
g=t.mean(2)/255;y=np.indices(a.shape)[0]/a.shape[0]
s=255*(np.clip(g*1.05,0,1)*(1-.45*np.clip((y-.40)/.16,0,1)))[...,None]*np.array([1.,.985,.97])
w=B*np.clip((g-.03)/.13,0,1.1)[...,None]**.8;A=a[...,None]
cv2.imwrite(O+'calf.jpg',(w*(1-A)+s*A).clip(0,255).astype(np.uint8),[1,93]);cv2.imwrite(O+'calf.png',np.dstack([s.clip(0,255),a*255]).astype(np.uint8))
# chalk: grey leggings to brand blue
t=cv2.imread(H+'chalk.jpg').astype(float);L=cv2.cvtColor(cv2.GaussianBlur(t.astype(np.uint8),(0,0),4),cv2.COLOR_BGR2LAB).astype(float)
c=1/(1+np.exp((L[...,2]-127.5)/1.6))/(1+np.exp((L[...,1]-130.5)/1.2))*np.clip((np.indices(t.shape[:2])[0]-850)/250,0,1)
c=soft(c,6)[...,None];g=t.mean(2,keepdims=True);s=(g+(t-g)*.8)*1.05;g=g/255
b=B*np.clip(g/.42,0,1.15)**1.35+255*np.clip((g-.42)/.5,0,1)
cv2.imwrite(O+'chalk.jpg',(s*(1-c)+b*c).clip(0,255).astype(np.uint8),[1,93])

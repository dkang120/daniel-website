import cv2, numpy as np
P='/tmp/px/big_%s.jpg'
def rd(n): return cv2.imread(P%n).astype(np.float32)/255
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def grade(im,exp=1.0,sat=.82,red=.0,bp=.035,gamma=1.0):
    im=np.clip((im-bp)/(1-bp),0,1)**gamma*exp
    L=(im@np.array([.0722,.7152,.2126],np.float32))[...,None]
    im=L+(im-L)*sat
    # Mike Jones' skin sits red; solidcore's sits amber: move a little red into green
    im[...,1]+=red*im[...,2]*.022; im[...,2]*=1-.03*red
    # shoulder on highlights so sweat glows, never clips
    im=im/(1+.18*np.maximum(im-.6,0)*2)
    hl=np.clip((L-.35)/.5,0,1)*red; im=im*(1-hl)+im*np.array([.80,.93,1.04],np.float32)*hl
    return np.clip(im,0,1)
def mask(im,m): return im*m[...,None]+np.array([.013,.012,.014],np.float32)*(1-m[...,None])
def grid(im):
    h,w=im.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); return x/w,y/h
def out(n,im,q=94):
    h,w=im.shape[:2]; rng=np.random.default_rng(7)
    g=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),.9)
    im=im+g[...,None]*.011; cv2.imwrite(f'/tmp/a/{n}.jpg',np.clip(im*255,0,255),[1,q])
# shoulders
im=grade(rd('8875069'),1.18,.80,1); x,y=grid(im)
m=1-sm(.0,.10,y*0+np.clip(x-.905,0,1))*(1-sm(.23,.30,y)); m*=1-sm(.90,1.0,x)*.0
out('shoulders',mask(im,m))
# back
im=grade(rd('8874446'),1.16,.80,1); x,y=grid(im); out('legs',mask(im,sm(.10,.20,y+x*0)*1+0*y))
im=grade(rd('8874563'),1.08,.80,1); out('arm',im)
im=grade(rd('8874392'),1.08,.80,1); out('chest',im)
# abs: blue kit
im=rd('136409'); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); 

from rembg import remove,new_session
import os
if not os.path.exists('/tmp/a/abs_m.png'):
    ss=new_session('u2net_human_seg')
    for n in('136409','sw_back'):
        a=remove(cv2.imread(P%n),session=ss,only_mask=True); cv2.imwrite('/tmp/a/%s_m.png'%n,a)
        print(n,a.shape,a.mean())

def bm(n):
    m=cv2.imread(f'/tmp/a/{n}_m.png',0).astype(np.float32)/255; return cv2.GaussianBlur(m,(0,0),1.6)
# back: body cut from the gym, background to black, hair edge kept soft
im=grade(rd('sw_back'),1.05,.86,0,.05); m=bm('sw_back'); x,y=grid(im)
soft=cv2.GaussianBlur(m,(0,0),14); m=np.maximum(m,soft*.55); m*=1-sm(.84,.885,x)
out('back',mask(im,m))
raw=rd('136409'); m=bm('136409'); im=grade(raw,1.55,.9,0,.03); x,y=grid(im)
# blue kit: dark, unsaturated cloth inside the body, between chest and ribs or below the waist
hsv=cv2.cvtColor(raw,cv2.COLOR_BGR2HSV); H,S,V=hsv[...,0],hsv[...,1],hsv[...,2]
cloth=((raw[...,0]>raw[...,2]*.93)).astype(np.float32)*m
cloth*=((y>.36)&(y<.74)&(x>.22)&(x<.505)|(y>.80)).astype(np.float32)
cloth=cv2.morphologyEx(cloth,cv2.MORPH_CLOSE,np.ones((15,15)));cloth=cv2.morphologyEx(cloth,cv2.MORPH_OPEN,np.ones((9,9)));
nn,lab,st,_=cv2.connectedComponentsWithStats((cloth>.5).astype(np.uint8)); keep=np.argsort(-st[1:,4])[:2]+1
cloth=np.isin(lab,keep).astype(np.float32)
cloth*=1-((x<.262)&(y>.80)|(x<.243)&(y>.6)|(x>.445)&(y>.80)|(x>.478)&(y<.45)).astype(np.float32)
cloth=cv2.GaussianBlur(cloth,(0,0),2)
cv2.imwrite('/tmp/a/cloth.png',(cloth*255).astype(np.uint8))
L=raw@np.array([.0722,.7152,.2126],np.float32); L=np.clip((L-.03)/.20,0,1.25)**.8
blue=np.array([1.0,.424,.012],np.float32); kit=L[...,None]*blue*.95+np.maximum(L-.8,0)[...,None]*.25
im=im*(1-cloth[...,None])+kit*cloth[...,None]
soft=cv2.GaussianBlur(m,(0,0),10); m=np.maximum(m,soft*.4)
out('abs',mask(im,m))

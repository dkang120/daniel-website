"""Uji hero photo: brings the temple red back up after the film grade. Both people are masked out, so skin stays as graded.
   Run after tools/grade_hero.py:  python3 tools/pop_uji.py"""
import numpy as np, cv2, subprocess, io, pathlib
from PIL import Image
ROOT=pathlib.Path(__file__).resolve().parent.parent
BASE='920f2d2'  # the film-graded photo; reading it from git means re-running never stacks
for f in ['hero-2-900','hero-2-2000','hero-2-focus-900','hero-2-focus-1400']:
    im=Image.open(io.BytesIO(subprocess.check_output(["git","show",f"{BASE}:images/{f}.webp"],cwd=ROOT)));a=np.asarray(im.convert('RGBA')).astype(np.float32)/255
    x=a[...,:3];hsv=cv2.cvtColor(x,cv2.COLOR_RGB2HSV);h,sa,v=[hsv[...,i] for i in range(3)]
    d=np.abs((h-6+180)%360-180);H,W=h.shape
    m=np.exp(-(d/16)**2)*np.clip((sa-.10)/.12,0,1)
    # leave the people alone: soft mask over faces/arms
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);xx/=W;yy/=H
    k=np.zeros((H,W),np.float32)
    P=((xx>.29)&(xx<.725)&(yy>.592)).astype(np.float32)
    for cx,cy,rx,ry in [(.436,.562,.036,.042),(.58,.55,.040,.046)]: P=np.maximum(P,((((xx-cx)/rx)**2+((yy-cy)/ry)**2)<1).astype(np.float32))
    k=cv2.GaussianBlur(P,(0,0),W/250)
    m=cv2.GaussianBlur((m*(1-k)).astype(np.float32),(0,0),W/700)
    hsv[...,1]=np.clip(sa*(1+.95*m),0,.9);hsv[...,2]=np.clip(v*(1+.10*m),0,1)
    y=cv2.cvtColor(hsv,cv2.COLOR_HSV2RGB)
    y=np.clip(.5+(y-.5)*1.08+.0,0,1)
    out=np.dstack([y,a[...,3]]);o=Image.fromarray((out*255+.5).astype(np.uint8));o=o if im.mode=='RGBA' else o.convert('RGB')
    o.save(f'{ROOT}/images/{f}.webp',quality=78, method=6)

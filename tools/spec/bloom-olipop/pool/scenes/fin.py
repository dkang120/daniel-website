import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
F='/home/user/daniel-website/tools/spec/bloom-olipop/pool/final/'
a=np.asarray(Image.open('pl/OVER.png').convert('RGB')).astype(float)/255;H,W=a.shape[:2]
m=gf(((np.minimum(a[...,1],a[...,2])-a[...,0]>.05)&(np.arange(W)[None]>2300)).astype(float),2).clip(0,1)[...,None]   # neighbour pool behind the palms
l=a.mean(2,keepdims=True);a=a*(1-m)+l*np.array([.42,.52,.16])*m
yy,xx=np.mgrid[:H,:W];k=np.zeros((H,W))
for cx,cy,r in((811,1122,190),(1080,1412,180)): k=np.maximum(k,gf((np.hypot(xx-cx,yy-cy)<r).astype(float),4))
k=k*(a[...,0]>a[...,1]*1.9)*(1-np.clip((a.min(2)-.45)/.2,0,1));k=gf(k,1)[...,None];a=a*(1-k)+a*np.array([1.06,.55,.62])*k
S=lambda im,n:im.convert('RGB').save(F+n+'.jpg',quality=92,subsampling=0)
S(Image.fromarray((a*255).clip(0,255).astype('uint8')),'above')
for s,n in(('EYE2','eye'),('STOP','stop'),('POSTER','poster'),('BB','billboard'),('PLUS','plus')): S(Image.open(f'pl/{s}.png'),n)
S(Image.open('pl/THREE.png'),'three');S(Image.open('pl/THREEM.png'),'three-m')

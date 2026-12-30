# deepen the small cherries. usage: chfix.py name "cx,cy,r cx,cy,r"
import sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
n=sys.argv[1]
for f in(f'pl/{n}.png',f'pl/{n}_cut.png'):
    a=np.asarray(Image.open(f)).astype(float)/255;H,W=a.shape[:2];yy,xx=np.mgrid[:H,:W];m=np.zeros((H,W))
    for q in sys.argv[2].split(): cx,cy,r=map(float,q.split(','));m=np.maximum(m,gf((np.hypot(xx-cx,yy-cy)<r).astype(float),5))
    c=a[...,:3];green=((c[...,1]>c[...,0]*.68)&(c[...,2]<c[...,1]*.8)).astype(float);hi=np.clip((c.min(2)-.52)/.2,0,1)
    k=(m*(1-np.clip(gf(green,1.5)*2,0,1))*(1-hi))[...,None];c=c*(1-k)+np.clip(c*np.array([1.02,.42,.52]),0,1)*k;a[...,:3]=c
    Image.fromarray((a*255).astype('uint8')).save(f.replace('.png','2.png') if '_cut' not in f else f'pl/{n}2_cut.png')

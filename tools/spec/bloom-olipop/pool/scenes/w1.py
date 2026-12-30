# recolour any blue/green water to the drink: hue mask, luminance -> pink ramp
import sys,numpy as np
from PIL import Image,ImageFilter
import colorsys
from scipy.ndimage import gaussian_filter as gf
def pink(a,mask,lo,hi,g=1.0,ramp=((0,(96,2,26)),(.28,(196,18,64)),(.55,(243,66,112)),(.78,(255,140,166)),(1,(255,244,244)))):
    L=(a@[.25,.6,.15]);t=np.clip((L-lo)/(hi-lo),0,1)**g
    s=[r[0] for r in ramp];C=np.array([r[1] for r in ramp])/255.
    P=np.stack([np.interp(t,s,C[:,i]) for i in range(3)],-1);return a*(1-mask[...,None])+P*mask[...,None]
def wmask(a,h0=.40,h1=.72,s0=.18,soft=1.2):
    mx=a.max(2);mn=a.min(2);d=mx-mn+1e-6;r,g,b=a[...,0],a[...,1],a[...,2]
    h=np.where(mx==g,2+(b-r)/d,np.where(mx==b,4+(r-g)/d,((g-b)/d)%6))/6;s=d/(mx+1e-6)
    m=np.clip((s-s0)/.12,0,1)*np.clip((h-h0)/.03,0,1)*np.clip((h1-h)/.03,0,1);return gf(m,soft)
if __name__=='__main__':
    for n in ('11208389','14024791','1460742','14267673','1426718','3186689'):
        a=np.asarray(Image.open(f'w/{n}.jpg').convert('RGB')).astype(float)/255;m=wmask(a);L=(a@[.25,.6,.15])[m>.5];lo,hi=np.percentile(L,[.5,99.7]);md=(np.median(L)-lo)/(hi-lo);g=np.log(.52)/np.log(md)
        Image.fromarray((pink(a,m,lo,hi,g)*255).clip(0,255).astype('uint8')).save(f'w/P{n}.png')

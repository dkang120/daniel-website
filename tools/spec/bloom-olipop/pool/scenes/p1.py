# recolour water. crop = full-res x0..4800,y0..6000 -> 2400x3000
import numpy as np,sys
F=sys.argv[1] if len(sys.argv)>1 else 'st'
from PIL import Image,ImageFilter
Image.MAX_IMAGE_PIXELS=None
im=Image.open('pl/pool.jpg').convert('RGB').resize((4500,2998),Image.LANCZOS)
im.crop((0,0,3600,2998)).save('pl/base.png')
a=np.asarray(im.crop((0,0,3600,2998))).astype(float)/255
H,W=a.shape[:2];yy,xx=np.mgrid[:H,:W]
r,g,b=a[...,0],a[...,1],a[...,2]
# fit circle from cyan mask
m=((b-r)>.25)&(xx<1700)&(yy>500)&(yy<1900)
ys,xs=np.where(m);x0,x1=np.percentile(xs,[.05,99.95]);y0,y1=np.percentile(ys,[.05,99.95]);print(x0,x1,y0,y1)
cx,cy=(x0+x1)/2,(y0+y1)/2;R=((x1-x0)+(y1-y0))/4;cx,cy,R=962.,1199.,656.
d=np.hypot(xx-cx,yy-cy)/R
circ=np.clip((1.016-d)*R/4,0,1)
sat=np.clip(((b-r)-.10)/.18,0,1)
M=circ*np.asarray(Image.fromarray((sat*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)))/255.
L=.2*r+.55*g+.25*b
lo,hi=.22,.70;t=np.clip((L-lo)/(hi-lo),0,1.25)
stops=np.array([0,.45,.85,1.05,1.25]);C=np.array([[150,8,44],[222,34,84],[246,84,126],[252,150,172],[255,240,242]])/255.
ramp=lambda C:np.stack([np.interp(t,stops,np.array(C)[:,i]/255.) for i in range(3)],-1)
YE=[[150,95,0],[232,176,10],[250,212,40],[255,234,130],[255,250,228]];PK=[[150,8,64],[226,40,110],[250,98,150],[253,165,190],[255,240,244]];OR=[[150,40,0],[232,92,8],[252,130,24],[255,178,96],[255,242,226]]
P=ramp(C*255)
if F=='co': P=ramp(OR)
if F=='rl':
    u=np.clip(((yy-cy)*.93-(xx-cx)*.37)/R*.62+.44,0,1);u=(u*u*(3-2*u))[...,None];P=ramp(YE)*(1-u)+ramp(PK)*u
# grenadine settling: deeper toward lower left
k=np.clip(((cx-xx)*.6+(yy-cy)*.8)/R*.5+.5,0,1)[...,None]
P=P*(1-k*.0)+0;P=P**(1+(.35 if F=='st' else .12)*k)
# turquoise bits elsewhere left alone
o=a*(1-M[...,None])+P*M[...,None]
Image.fromarray((o*255).clip(0,255).astype('uint8')).save(f'pl/w_{F}.png')
np.save('pl/circ.npy',np.array([cx,cy,R]))

import subprocess,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as gf
a=np.asarray(Image.open('pl/zwide2.png').convert('RGB')).astype(float);W=a.shape[1];g=np.stack([gf(a[...,c],1) for c in range(3)],-1);md=np.array([222,34,84.]);k=(np.clip((2000-np.arange(W))/500,0,1)*.38)[None,:,None]
Image.fromarray((g*(1-k)+md*k if 0 else a*(1-k)+md*k).clip(0,255).astype('uint8')).save('pl/bbg.png')
subprocess.run(['node','ty.js','/tmp/w/pl/bbg.png','/tmp/w/o/bb.png','3360','1000','440','125','98','Shirley|You Jest','/tmp/w/pl/zwide2_cut.png'],check=True)
exec(open('s/comp.py').read().split('# 1 billboard')[0])
im=plate('3dd25591083c56cd');d=ImageDraw.Draw(im);d.rectangle((197,427,600,441),fill=(66,52,50));d.rectangle((155,440,252,449),fill=(58,48,48));d.rectangle((306,437,366,450),fill=(58,48,48))
q=[(179.6,255.9),(767.4,262.3),(773.4,426),(174.4,423.4)];P=put(up(im),'bb',q,tone=(.98,.98,1),lift=5);grain(P,3).crop((150,300,2450,1594)).save('pl/BB.png')
p=Image.open('pl/POSTER.png').convert('RGB');p=p.crop((60,0,1760,2400));p.save('o/shelp.png')
im=plate('002b54a615993dca');q=[(268.6,175.6),(555.8,175.8),(568.6,572),(294.4,602.4)];P=put(up(im),'shelp',q,tone=(.93,.93,.94),lift=6,blur=.7);grain(P,2.2).crop((60,60,1960,1920)).save('pl/STOP.png')

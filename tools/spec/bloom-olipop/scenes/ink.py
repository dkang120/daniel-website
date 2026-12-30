from PIL import Image;import numpy as np
for n,(x0,x1,y0,y1) in {'wide':(0,.42,0,1),'lineup':(0,.5,.45,.63),'port':(0,1,0,.36),'shel':(0,1,0,.18)}.items():
    a=np.array(Image.open(f'/tmp/w/o/{n}.png').convert('RGB')).astype(int);H,W=a.shape[:2];s=a[int(y0*H):int(y1*H),int(x0*W):int(x1*W)];m=np.abs(s-[255,241,220]).max(2)<6
    ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];print(n,'x',round(xs.min()/W+x0,3),round(xs.max()/W+x0,3),'w',round((xs.max()-xs.min())/W,3),'y',round(ys.min()/H+y0,3),round(ys.max()/H+y0,3))

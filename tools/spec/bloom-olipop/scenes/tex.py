import json,urllib.request,io,numpy as np
from PIL import Image,ImageFilter
P=json.load(open('/tmp/w/bloom-pop.json'));K={'st':17,'rl':20,'co':21,'wl':22,'sc':23}
for k,i in K.items():
    b=urllib.request.urlopen(urllib.request.Request(P[i],headers={'User-Agent':'Mozilla/5.0'})).read()
    im=Image.open(io.BytesIO(b)).convert('RGBA');im=im.crop(im.getbbox());print(k,im.size)
    im=im.resize((723,1402),Image.LANCZOS) if im.size!=(723,1402) else im
    a=np.array(im).astype(float);H,W=a.shape[:2];al=a[...,3]>200
    L=[];R=[]
    for y in range(H):
        r=np.where(al[y])[0];L.append(r.min() if len(r) else np.nan);R.append(r.max() if len(r) else np.nan)
    L=np.array(L);R=np.array(R)
    if k=='st': np.save('/tmp/w/tex/prof.npy',np.stack([L,R]))
    # column shading from plain rows (between text), body only
    rows=list(range(196,214))+list(range(1118,1138))+list(range(1186,1196))+list(range(1232,1262))
    lum=a[...,:3].mean(2)[rows]; lum=lum/np.nanmedian(lum[:,200:520],1,keepdims=True); p=np.median(lum,0)
    p=np.convolve(np.pad(p,12,'edge'),np.ones(25)/25,'valid'); p[:14]=p[14];p[-14:]=p[-15]; p=np.clip(p,.72,1.3)
    a[...,:3]=np.clip(a[...,:3]/p[None,:,None]**(.0),0,255)
    TW=3072;TH=H*2;src=Image.fromarray(a.astype('uint8')).convert('RGB').resize((W*2,TH),Image.LANCZOS);s=np.array(src)
    th=(np.arange(TW)/TW-.5)*2*np.pi; lim=np.radians(74); out=np.zeros((TH,TW,3),'uint8')
    front=np.abs(th)<=lim
    for y in range(TH):
        l,r=L[y//2],R[y//2]
        if np.isnan(l): continue
        c=(l+r)/2;q=(r-l)/2; x=(c+q*np.sin(np.clip(th,-lim,lim)))*2
        xi=np.clip(x,0,W*2-2);f=xi-np.floor(xi);i0=xi.astype(int);row=s[y,i0]*(1-f)[:,None]+s[y,i0+1]*f[:,None]
        out[y]=row
    # back: plain column color blurred so side text does not smear
    e=np.median(np.concatenate([s[:,int(W*2*.09):int(W*2*.12)],s[:,int(W*2*.90):int(W*2*.915)]],1),1)
    ee=np.array(Image.fromarray(e[:,None].astype('uint8')).filter(ImageFilter.MedianFilter(3))).astype(float)
    w=np.clip((np.abs(th)-np.radians(64))/np.radians(8),0,1)[None,:,None]
    out=(out*(1-w)+ee*w).astype('uint8')
    Image.fromarray(out).save(f'/tmp/w/tex/{k}.png')

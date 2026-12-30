import numpy as np
from PIL import Image,ImageFilter,ImageDraw,ImageEnhance
O='/tmp/w/o/';D='/tmp/w/oi/';K=2.5
def H(src,dst):
    A=[];b=[]
    for (x,y),(u,v) in zip(dst,src): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];b+=[u,v]
    return np.linalg.solve(np.array(A,float),np.array(b,float))
def put(P,art,q,box=None,tone=(1,1,1),lift=0,blur=.9):
    """art pixels box corners -> plate quad q (original plate px)"""
    a=Image.open(O+art+'.png').convert('RGBA');w,h=box[2:] if box else a.size;ox,oy=box[:2] if box else (0,0)
    c=[(ox,oy),(ox+w,oy),(ox+w,oy+h),(ox,oy+h)];SS=2
    hm=H(c,[(x*K*SS,y*K*SS) for x,y in q]);W=(P.width*SS,P.height*SS)
    f=a.filter(ImageFilter.GaussianBlur(max(.1,w/((q[1][0]-q[0][0])*K*SS)*.45)))
    r=f.transform(W,Image.PERSPECTIVE,hm,Image.BICUBIC).resize(P.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    x=np.array(r).astype(float);x[...,:3]=np.clip(x[...,:3]*np.array(tone)+lift,0,255);r=Image.fromarray(x.astype('uint8'));P.paste(r.convert('RGB'),(0,0),r.getchannel('A'));return P
def grain(P,s,seed=1):
    r=np.random.default_rng(seed);a=np.array(P).astype(float);n=r.normal(0,s,a.shape[:2]);n=(n+np.roll(n,1,0)+np.roll(n,1,1)+np.roll(n,(1,1),(0,1)))/2
    return Image.fromarray(np.clip(a+n[...,None],0,255).astype('uint8'))
def plate(i): 
    im=Image.open(D+i+'.jpg').convert('RGB');return im
def up(im): return im.resize((int(im.width*K),int(im.height*K)),Image.LANCZOS)
# 1 billboard, with the cherries breaking the top edge
im=plate('68761aa68bcec000');im=im.filter(ImageFilter.MedianFilter(3));d=ImageDraw.Draw(im)
sky=im.crop((400,60,520,72)).resize((1,1)).getpixel((0,0))
base=np.array(im).astype(float)  # clear the birds on the top edge
for x in range(300,920): base[78:89,x]=base[74:77,x].mean(0)
im=Image.fromarray(base.astype('uint8'));d=ImageDraw.Draw(im);im.paste(im.crop((258,351,322,375)),(191,352));im.paste(im.crop((330,348,430,369)),(489,346))
q=[(104.8,89),(919,89.8),(934.4,326),(116,340.5)];P=up(im)
put(P,'wide',q,tone=(.95,.93,.97),lift=4);put(P,'wide-ext',q,box=(0,520,3360,980),tone=(.95,.93,.97),lift=4)
grain(P,3).crop((0,0,2560,1500)).save(O+'M1.jpg',quality=92)
# 2 billboard, blue sky
im=plate('3dd25591083c56cd');d=ImageDraw.Draw(im);d.rectangle((197,427,600,441),fill=(66,52,50));d.rectangle((155,440,252,449),fill=(58,48,48));d.rectangle((306,437,366,450),fill=(58,48,48))
q=[(179.6,255.9),(767.4,262.3),(773.4,426),(174.4,423.4)];P=put(up(im),'lineup',q,tone=(.98,.98,1),lift=5);grain(P,3).crop((150,250,2310,1700)).save(O+'M2.jpg',quality=92)
# 3 bus shelter
im=plate('002b54a615993dca');q=[(268.6,175.6),(555.8,175.8),(568.6,572),(294.4,602.4)];P=put(up(im),'shel',q,tone=(.93,.93,.94),lift=6,blur=.7);grain(P,2.2).crop((60,60,1960,1920)).save(O+'M3.jpg',quality=92)
# 4 second bus shelter
im=plate('11859628261c6264');q=[(344.5,64.5),(657,81),(650,597),(337.5,613.5)];P=put(up(im),'shel2',q,tone=(.88,.88,.9),lift=6,blur=.7);grain(P,2.2).save(O+'M4.jpg',quality=92)

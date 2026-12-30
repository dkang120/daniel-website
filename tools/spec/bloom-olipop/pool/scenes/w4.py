import sys;sys.path.insert(0,'/tmp/w/s');from w1 import *
import os
im=Image.open('/tmp/w/pl/F/1426718.jpg').convert('RGB');print(im.size)
def mk(box,size,out,flip=False):
    a=im.crop(box);a=a.transpose(Image.FLIP_LEFT_RIGHT) if flip else a;a=np.asarray(a.resize(size,Image.LANCZOS)).astype(float)/255
    L=a@[.25,.6,.15];lo,hi=np.percentile(L,[.2,99.9]);md=(np.median(L)-lo)/(hi-lo);Image.fromarray((pink(a,np.ones(L.shape),lo,hi,np.log(.43)/np.log(md)).clip(0,1)*255).astype('uint8')).save('/tmp/w/pl/'+out)
W,H=im.size;h=int(W*1000/3360);mk((0,int(H*.5),W,int(H*.5)+h),(3360,1000),'macw.png',True);h=int(W*9/16);mk((0,0,W,h),(3200,1800),'mact.png',True)

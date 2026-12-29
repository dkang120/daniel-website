# Cut figures out of the black: outline light closes the shape, holes get filled.
# Source photos were generated with Figma's image tool; put them in ./figures/ to re-run.
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
from concurrent.futures import ThreadPoolExecutor
def f(n):
  a=Image.open(f'./figures/{n}.png').convert('RGB');x=np.asarray(a).astype(float);l=x.max(2)
  l=N.gaussian_filter(l,1.2);m=l>(34 if n in('wide','tall') else 16)
  P={'wide':[(400,300),(620,300),(628,560),(700,700),(600,775),(540,712),(485,712),(430,775),(320,700),(396,560)],'lunge':[(470,690),(800,680),(806,768),(700,797),(600,803),(520,790)]}.get(n)
  if P:
    q=Image.new('L',(m.shape[1],m.shape[0]));ImageDraw.Draw(q).polygon(P,fill=1);m=m|(np.asarray(q)>0)
  p=60;m=np.pad(m,p)
  if n=='back':m[p+1060:p+1075,p+372:p+680]=True
  if n=='tall':
    hi=np.pad(l>70,p);u=N.binary_closing(hi,iterations=3);m=N.binary_closing(np.pad(l>48,p),iterations=9);m[:p+345]=u[:p+345];yy,xx=np.ogrid[:m.shape[0],:m.shape[1]];m|=((xx-p-511)/59)**2+((yy-p-226)/64)**2<1
  else:m=N.binary_closing(m,iterations=14)
  m=N.binary_fill_holes(m);m=N.binary_opening(m,iterations=2)
  L,k=N.label(m);s=N.sum(m,L,range(1,k+1));m=(L==1+int(np.argmax(s)))[p:-p,p:-p]
  A=N.gaussian_filter(m.astype(float),2.2 if n in('tall','wide') else 1.1);A=np.clip((A-.42)/.3,0,1)
  # tone: crush to light and shadow
  t=np.clip((N.gaussian_filter(x.max(2),1.6 if n=='plank' else .9)-(30 if n=='plank' else 38))/190,0,1)**(1.9 if n=='plank' else 1.15)
  Image.fromarray((np.dstack([t*255,t*255,t*255,A*255])).astype('uint8'),'RGBA').save(f'./figures/cut-{n}.png')
  ys,xs=np.where(m);return n,xs.min(),xs.max(),ys.min(),ys.max(),a.size
with ThreadPoolExecutor(5) as t:
  for r in t.map(f,['wide','lunge','tall','plank','back']):print(*r)

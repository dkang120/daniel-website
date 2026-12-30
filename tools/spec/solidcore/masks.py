import sys,numpy as np
from PIL import Image
from rembg import new_session,remove
s=new_session('birefnet-general-lite')
for f in ['1747240549807','1747239685045','1747239069226']:
  im=Image.open(f'/tmp/rf/B_{f}.jpg').convert('RGB'); im.thumbnail((3600,3600))
  m=remove(im,session=s,only_mask=True); m.save(f'/tmp/rf/t/m_{f}.png')

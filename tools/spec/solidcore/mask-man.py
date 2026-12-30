from PIL import Image
from rembg import new_session,remove
s=new_session('birefnet-general-lite')
im=Image.open('/tmp/w/p36828302.jpg').convert('RGB').crop((1400,700,1980,1340)); im=im.point(lambda v:min(255,int((v/255)**.6*255)))
remove(im,session=s,only_mask=True).save('/tmp/a/man.png')

from PIL import Image
import os
R='/home/user/daniel-website/images/'
I=lambda n:Image.open(f'/tmp/a/{n}.png').convert('RGB')
def sv(im,n,w,cap=195):
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    for q in range(88,30,-4):
        im.save(R+n,quality=q,method=6)
        if os.path.getsize(R+n)<cap*1000:break
    print(n,im.size,q,os.path.getsize(R+n)//1000)
r,s,d=I('s_roof'),I('s_station'),I('s_dundas')
sv(r.crop((0,60,3600,2160)),'sc8-roof.webp',2400);sv(r.crop((860,60,2640,2400)),'sc8-roof-tall.webp',1290)
sv(s,'sc8-station.webp',2400);sv(s.crop((560,150,2090,1839)),'sc8-station-tall.webp',1290)
sv(d.crop((300,300,2700,1650)),'sc8-subway.webp',2400);sv(d.crop((420,380,1800,1620)),'sc8-subway-tall.webp',1290)
for i in (1,2,3):sv(I(f's_ph{i}').crop((55,45,845,1595)),f'sc8-post{i}.webp',790)
sv(I('o_end'),'sc8-end.webp',2400);sv(I('o_endt'),'sc8-end-tall.webp',1290)
sv(I('o_home'),'sc8-tile.webp',1200)
o=r.crop((640,240,2900,1427)).resize((1200,630));o.save(R+'og-solidcore.jpg',quality=88)

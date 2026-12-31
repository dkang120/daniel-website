"""Final art (final/*.jpg) -> images/bloom-*.webp under 200 KB, plus og-bloom.jpg.
The first two phone pictures are capped lower (900 wide, about 90 and 110 KB) so the first one shows in under 2.5 s on a slow phone."""
import pathlib
from PIL import Image
D=pathlib.Path(__file__).parent/'final';R=pathlib.Path(__file__).resolve().parents[4]/'images'
def save(im,name,w,cap=195000):
    im=im.convert('RGB');im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    for q in range(84,20,-3):
        im.save(R/f'{name}.webp',quality=q,method=6)
        if (R/f'{name}.webp').stat().st_size<cap: break
    print(name,im.size,q,(R/f'{name}.webp').stat().st_size//1000)
o=lambda n:Image.open(D/f'{n}.jpg')
a=o('above');save(a.crop((0,470,3600,2495)),'bloom-above',1800);p=a.crop((0,0,1900,2375));save(p,'bloom-above-m',900,92000)
e=o('eye');save(e.crop((0,250,3000,1938)),'bloom-eye',1900);save(e.crop((520,0,2121,2001)),'bloom-eye-m',900,110000)
for n,w in(('stop',1300),('poster',1200),('billboard',2000),('plus',1200),('three',2000)): save(o(n),'bloom-'+n,w)
save(o('three-m'),'bloom-three-m',1000);save(o('billboard').crop((60,0,1960,1294)),'bloom-billboard-m',1000)
save(e.crop((540,600,1740,2001)).crop((0,0,1120,1400)),'bloom-cherry',1000);save(a.crop((280,520,1680,2270)),'bloom-pool',1000)
g=a.crop((0,150,3600,2040)).resize((1200,630),Image.LANCZOS);g.save(R/'og-bloom.jpg',quality=86)

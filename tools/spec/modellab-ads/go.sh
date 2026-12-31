cd /tmp/w; node tex.js; for k in dip bf; do python3 sc.py $k ${3:-5e1510} $1 $2 /tmp/w/r/${k}_p.png >r/l_$k 2>&1; done; node ov.js _p
python3 -c "
from PIL import Image
W=Image.new('RGB',(1640,1010),'white')
for i,n in enumerate(('dip','bf')):W.paste(Image.open(f'r/{n}_ad_p.png').convert('RGB').resize((800,1000)),(i*820,0))
W.save('r/p.png')"

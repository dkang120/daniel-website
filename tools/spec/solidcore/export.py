# Web images for the page, from the repo root. python3 export.py <graded photos> <rendered pieces>
import sys
from PIL import Image

G, R = (p.rstrip('/') + '/' for p in sys.argv[1:3])


def save(src, name, size, q):
    Image.open(src).convert('RGB').resize(size, Image.LANCZOS).save(f'images/sc6-{name}.webp', quality=q, method=6)


for n, q in (('toes', 82), ('knot', 82), ('ribs', 82), ('close', 82), ('stairs', 66), ('door', 74)):
    save(R + n + '.png', n, (1280, 1920), q)
# The opening has no type in it: the page sets the line and moves the brackets
save(G + '6800692.jpg', 'open', (2400, 1600), 80)
save(G + '6800694.jpg', 'open-tall', (1280, 1920), 80)
Image.open(R + 'open.png').convert('RGB').crop((0, 215, 3000, 1790)).resize((1200, 630), Image.LANCZOS).save('images/og-solidcore.jpg', quality=88)

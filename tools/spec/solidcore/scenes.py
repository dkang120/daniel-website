# The two places. python3 scenes.py <photo folder> <out folder>. Real photos; only the paint and vinyl are added.
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

H, O = (p.rstrip('/') + '/' for p in sys.argv[1:3])
BLUE = np.array([255, 108, 3.])
COND, LOGO = 'fonts/heros-cn-bold.woff2', 'fonts/heros-bold.woff2'


def text(size, items):
    """White on black mask at the given size. items: (text, font file, px, x, y, anchor)."""
    im = Image.new('L', size)
    d = ImageDraw.Draw(im)
    for t, f, px, x, y, a in items:
        d.text((x, y), t, fill=255, font=ImageFont.truetype(f, px), anchor=a)
    return im


def bracket(im, x, y, w, h, s, right=False):
    d = ImageDraw.Draw(im)
    d.rectangle([x + w - s if right else x, y, x + w if right else x + s, y + h], fill=255)
    for yy in (y, y + h - s * .8):
        d.rectangle([x, yy, x + w, yy + s * .8], fill=255)


def warp(im, quad, shape):
    w, h = im.size
    m = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad))
    return cv2.warpPerspective(np.array(im), m, (shape[1], shape[0]), flags=cv2.INTER_AREA).astype(np.float32) / 255


# ---- Stairs between two escalators
t = cv2.imread(H + 'stairs.jpg').astype(np.float32)
k = 2.25
g = t.mean(2)
grey = g[..., None] * .3 + t * .7
quad = [[607 * k, 912 * k], [772 * k, 912 * k], [946 * k, 1722 * k], [424 * k, 1722 * k]]
full = Image.new('L', (1000, 3000), 255)
zone = np.zeros(g.shape, np.uint8)
pts = np.array([[607, 911], [772, 911], [778, 960], [788, 1015], [800, 1060], [812, 1120], [858, 1310], [885, 1480], [905, 1520], [934, 1650], [941, 1722], [428, 1722], [436, 1650], [465, 1520], [484, 1480], [516, 1310], [566, 1120], [577, 1060], [588, 1015], [600, 960]]) * k
cv2.fillPoly(zone, [pts.astype(int)], 1)
zone = cv2.GaussianBlur(zone.astype(np.float32), (0, 0), 1.5)
loc = cv2.GaussianBlur(g, (0, 0), 30)
prof = cv2.GaussianBlur(cv2.blur(g, (121, 1)), (0, 0), 1.2)      # brightness down the flight, row by row
base = cv2.GaussianBlur(prof, (1, 0), sigmaX=1, sigmaY=16)
riser = 1 - np.clip((prof - base * 1.02) / (base * .16), 0, 1)
under = np.clip(cv2.GaussianBlur(np.roll(1 - riser, 7, 0), (0, 0), 4), 0, 1) * .32   # shadow just below each nosing
art = Image.new('L', (1000, 3000))
bracket(art, 40, 640, 190, 2300, 74)
bracket(art, 770, 640, 190, 2300, 74, True)
white = warp(art, quad, g.shape)
lum = np.clip(cv2.GaussianBlur(g, (0, 0), 1.6) / 46, .35, 1.7)[..., None]
vinyl = BLUE * .80 * lum * (1 - white[..., None]) + np.array([236, 236, 232.]) * np.clip(lum * .35 + .62, 0, 1.04) * white[..., None]
vinyl *= (1 - under)[..., None]
A = (zone * riser)[..., None] * .97
o = grey * (1 - A) + vinyl * A
fq = [[402 * k, 1775 * k], [962 * k, 1775 * k], [1046 * k, 1982 * k], [318 * k, 1982 * k]]
m = Image.new('L', (1600, 900), 255)
mat = warp(m, fq, g.shape)
f = text((1600, 900), [('YOU GO', COND, 430, 800, 384, 'mm'), ('[solidcore]', LOGO, 104, 800, 790, 'mm')])
f = warp(f, fq, g.shape)
fl = np.clip(cv2.GaussianBlur(g, (0, 0), 2) / 118, .3, 1.35)[..., None] * (1 + (g / cv2.GaussianBlur(g, (0, 0), 5) - 1) * .22)[..., None]
v = BLUE * fl * .92 * (1 - f[..., None]) + np.array([240, 240, 238.]) * np.clip(fl, 0, 1.03) * f[..., None]
lip = np.roll(mat, 7, 0) * (1 - mat)                                 # the vinyl has a thickness: a thin shadow, a lit edge
o *= (1 - .55 * cv2.GaussianBlur(lip, (0, 0), 3))[..., None]
o = o * (1 - mat[..., None]) + v * mat[..., None]
o = o[int(60 * k):, :][:, :]
h = o.shape[0]
w = int(h * 2 / 3)
x0 = int(683 * k - w / 2)
cv2.imwrite(O + 'stairs.png', o[:, x0:x0 + w].clip(0, 255))

# ---- Studio door: the wall painted brand blue, brackets painted either side of the door
t = cv2.imread(H + 'door.jpg').astype(np.float32)
k = 3000 / 1620
g = t.mean(2)
lab = cv2.cvtColor(cv2.GaussianBlur(t, (0, 0), 1.2).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)
light = np.clip((g - 78) / 26, 0, 1)
wall = np.clip((124 - lab[..., 2]) / 6, 0, 1)
plinth = np.zeros_like(g)
plinth[int(1440 * k):int(1706 * k)] = 1
plinth *= np.clip((g - 70) / 25, 0, 1)
hole = np.ones_like(g)
hole[int(436 * k):int(1612 * k), int(553 * k):int(1066 * k)] = 0
hole[int(896 * k):int(1024 * k), int(1092 * k):int(1174 * k)] = 0
hole[int(1579 * k):int(1612 * k), int(526 * k):int(1078 * k)] = 0
hole = cv2.GaussianBlur(hole, (0, 0), 1.2)
paint = np.maximum(wall, plinth) * light * hole
paint[int(1706 * k):] = 0
art = Image.new('L', (t.shape[1], t.shape[0]))
s = 58 * k
bracket(art, 406 * k, 437 * k, 108 * k, 1170 * k, s)
bracket(art, 1106 * k, 437 * k, 108 * k, 1170 * k, s, True)
art = np.maximum(np.array(art), np.array(text(art.size, [('YOU GO', COND, int(312 * k), 810 * k, 284 * k, 'mm'), ('[solidcore]', LOGO, int(38 * k), 296 * k, 1664 * k, 'lm')]))).astype(np.float32) / 255
rng = np.random.default_rng(4)                                      # a roller edge on plaster is never ruler straight
wob = [cv2.GaussianBlur(rng.normal(0, 1, g.shape).astype(np.float32), (0, 0), 9) * 9 * 1.1 for _ in 'xy']
yy, xx = np.indices(g.shape, np.float32)
art = cv2.remap(art, xx + wob[0], yy + wob[1], cv2.INTER_LINEAR)
grain = np.clip((g / cv2.GaussianBlur(g, (0, 0), 7) - .9) / .05, .86, 1)     # paint misses the pits
art = (cv2.GaussianBlur(art, (0, 0), 1.3) * grain)[..., None]
base = np.where(np.arange(g.shape[0])[:, None] > 1446 * k, 162, 186)
rel = np.clip(g / cv2.GaussianBlur(g, (0, 0), 60), .5, 1.25)
sh = np.clip(g / base, .45, 1.2) ** 1.25 * .6 + rel * .4
jamb = np.zeros_like(g)                                               # the reveal turns away from the light
jamb[int(436 * k):int(1600 * k), int(530 * k):int(554 * k)] = 1
jamb[int(436 * k):int(1600 * k), int(1064 * k):int(1084 * k)] = 1
jamb = cv2.GaussianBlur(jamb, (0, 0), 3)
sh = sh * (1 - jamb) + np.minimum(sh, 1) * .8 * jamb
sh = sh[..., None]
p = BLUE * sh * .93 * (1 - art) + np.array([238, 236, 232.]) * np.clip(sh, 0, 1.04) * art
A = paint[..., None]
rest = g[..., None] * .55 + t * .45
o = rest * (1 - A) + p * A
o = o[int(60 * k):int(1725 * k), int(255 * k):int(1365 * k)]
cv2.imwrite(O + 'door.png', o.clip(0, 255))

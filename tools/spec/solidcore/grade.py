# One shoot, one cobalt backdrop. python3 grade.py <photo folder> <out folder> <photo ids...>
# The grey studio paper becomes brand blue; its real light and shadows stay. Skin stays skin.
import sys
import cv2
import numpy as np
from PIL import Image
from pymatting import estimate_alpha_cf, estimate_foreground_ml
from rembg import new_session, remove

H, O = (p.rstrip('/') + '/' for p in sys.argv[1:3])
BLUE = np.array([255, 108, 3.])
sess = [new_session(m) for m in ('isnet-general-use', 'u2net_human_seg')]


# Edges checked by eye where the floor shadow is as warm as the skin: (photo, 0 backdrop or 1 body, outline in 3200px coordinates)
HINTS = [('6800668', 0, [(1263, 3513), (1420, 3500), (1367, 3527), (1313, 3560), (1240, 3581), (1200, 3585), (1223, 3563), (1257, 3530)]),
         ('6800668', 1, [(1453, 3503), (1393, 3540), (1333, 3577), (1260, 3600), (1210, 3610), (1210, 3677), (1243, 3714), (1330, 3732), (1560, 3734), (1690, 3708), (1690, 3517)]),
         ('6800668', 0, [(1506, 1178), (1498, 1252), (1518, 1252)]),
         ('6800694', 1, [(3199, 2150), (3199, 4799), (2400, 4799), (2400, 3300), (2900, 2900)]),
         ('6800696', 0, [(2289, 4254), (2301, 4256), (2303, 4300), (2304, 4372), (2295, 4340), (2290, 4300)])]


def matte(t, name):
    """Real matting: a sure body, a sure backdrop, and the edge between solved from the photo."""
    h, w = t.shape[:2]
    im = Image.fromarray(t[..., ::-1]).resize((1400, 1400 * h // w), Image.LANCZOS)
    ms = [np.array(remove(im, session=s, only_mask=True)).astype(np.float32) / 255 for s in sess]
    sm = np.array(im).astype(np.float32)
    lab = cv2.cvtColor(cv2.GaussianBlur(sm, (0, 0), 1.5).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
    lum = sm.mean(2)
    skin = (lab[..., 2] > 133) & (lum > 25)
    cloth = lum < 22
    wall = (lab[..., 2] < 127.5) & (lum > 48)
    m = np.maximum(*ms)
    near = cv2.dilate((m > .3).astype(np.uint8), np.ones((25, 25)))
    body = ((m > .5) | ((skin | cloth) & (near > 0))) & ~wall
    body = cv2.morphologyEx(body.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5)))
    body = cv2.morphologyEx(body, cv2.MORPH_CLOSE, np.ones((5, 5)))
    fg = cv2.erode(body, np.ones((9, 9)))
    bg = 1 - cv2.dilate(body, np.ones((11, 11)))
    tri = np.full(m.shape, .5)
    tri[fg > 0] = 1
    tri[bg > 0] = 0
    for who, v, pts in HINTS:
        if who == name:
            cv2.fillPoly(tri, [(np.array(pts) * 1400 / w).round().astype(int)], v)
    a = estimate_alpha_cf(sm.astype(np.float64) / 255, tri, cg_kwargs={'rtol': 1e-5})
    return np.clip(cv2.resize(a.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC), 0, 1)


for n in sys.argv[3:]:
    t8 = cv2.imread(H + n + '.jpg')
    h, w = t8.shape[:2]
    a = matte(t8, n)
    t = t8.astype(np.float32) / 255
    f = estimate_foreground_ml(t.astype(np.float64), a.astype(np.float64)).astype(np.float32)
    g = t.mean(2)
    # Backdrop: only its brightness is kept
    ref = np.percentile(g[a < .02], 60)
    hole = (a > .05).astype(np.uint8)
    k = cv2.GaussianBlur(np.clip(g / ref, 0, 2.2), (0, 0), 1.5)
    clean = (cv2.dilate(hole, np.ones((9, 9))) == 0).astype(np.float32)   # keep body colour out of the backdrop edge
    fill = cv2.GaussianBlur(k * clean, (0, 0), 14) / np.maximum(cv2.GaussianBlur(clean, (0, 0), 14), 1e-3)
    floor = (np.arange(h)[:, None] > .7 * h) & (h > w)                     # contact shadows stay dark right up to the body
    fill = np.where(floor, np.minimum(k, fill), fill)
    k = np.where(clean > 0, k, np.where(cv2.GaussianBlur(clean, (0, 0), 14) > .02, fill, k))
    bg = BLUE * np.clip(k, 0, 1)[..., None] ** 1.35 + (np.array([255, 190, 140.]) - BLUE) * (.34 * (1 - np.exp(-np.clip(k - 1, 0, None) / .55)))[..., None]
    # Body: one exposure across the shoot, firmer contrast, cloth keeps its detail
    lit = g[(a > .95) & (g > .25)]
    x = f * (.70 / np.percentile(lit, 90)) * np.array([.97, .985, 1.06])
    L = np.clip(x.mean(2, keepdims=True), 1e-3, None)
    N = np.where(L < .5, .5 * (L / .5) ** 1.18, 1 - .5 * ((1 - np.clip(L, 0, 1)) / .5) ** 1.05)
    x = np.clip(x * N / L, 0, 1)
    x = x + .022 * np.clip(1 - L / .12, 0, 1) + .35 * L * np.clip(1 - L / .14, 0, 1)
    # Blue light bouncing off the paper onto the edges and the shadow side
    air = cv2.GaussianBlur(1 - a, (0, 0), w / 60)[..., None]
    x = 1 - (1 - x) * (1 - BLUE / 255 * (.26 * np.clip(air, 0, 1) ** 1.5 + .035 * np.clip(1 - L / .3, 0, 1)))
    A = a[..., None]
    o = x * 255 * A + bg * (1 - A) + np.random.default_rng(1).normal(0, 1.6, (h, w, 1))
    cv2.imwrite(O + n + '.jpg', o.clip(0, 255).astype(np.uint8), [1, 95])
    print(n, 'done', flush=True)

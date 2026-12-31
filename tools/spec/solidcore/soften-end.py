"""[solidcore] closing picture: the lit box inside the brackets used to start on a hard line, which crossed the thigh.
The light now falls off towards the top and bottom of the box, so no line shows between the bracket arms."""
import sys, numpy as np
from PIL import Image
def soften(src, out, x0, x1, top, bot, ramp_top, ramp_bot, q):
    im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    white = im.min(axis=2) > 200                       # the brackets themselves stay as they are (their soft rim too)
    lum = im.mean(axis=2)
    def k_at(edge, sign):                              # how much darker the picture is just outside the box
        a = lum[edge - sign * 8: edge - sign * 3] if sign > 0 else lum[edge + 3: edge + 8]
        b = lum[edge + 3: edge + 8] if sign > 0 else lum[edge - 8: edge - 3]
        a = a[:, x0 + 90:x1 - 90].mean(axis=0); b = b[:, x0 + 90:x1 - 90].mean(axis=0); m = b > 14
        return float(np.median(a[m] / b[m]))
    kt, kb = k_at(top, 1), k_at(bot, -1)
    s = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
    y = np.arange(im.shape[0], dtype=np.float32)
    f = np.ones_like(y)
    ft = kt + (1 - kt) * s((y - top) / ramp_top); fb = kb + (1 - kb) * s((bot - y) / ramp_bot)
    inside = (y >= top) & (y <= bot)
    f[inside] = np.minimum(ft, fb)[inside]
    g = np.ones(im.shape[:2], np.float32); g[:, x0:x1 + 1] = f[:, None]
    g[white] = 1
    res = im * g[..., None]
    for e, d in ((top, 1), (bot, -1)):                 # the old line was two soft rows: redraw them from the rows either side
        lo, hi = e - 2 * d, e + d
        for i, r in enumerate((e - d, e)):
            t = (i + 1) / 3
            row = res[lo] * (1 - t) + res[hi] * t
            keep = white[r] | white[lo] | white[hi]
            row[keep] = res[r][keep]
            res[r, x0:x1 + 1] = row[x0:x1 + 1]
    res = np.clip(res, 0, 255).astype(np.uint8)
    Image.fromarray(res).save(out, quality=q, method=6)
    print(out, "k top", round(kt, 3), "k bottom", round(kb, 3))
if __name__ == "__main__":
    I = sys.argv[1]; O = sys.argv[2]
    soften(I + "sc8-end.webp", O + "sc8-end.webp", 1199, 1604, 448, 962, 300, 150, 84)
    soften(I + "sc8-end-tall.webp", O + "sc8-end-tall.webp", 422, 877, 672, 1248, 340, 170, 84)

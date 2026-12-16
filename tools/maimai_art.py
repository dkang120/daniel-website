"""Draws the Mai Mai placeholder art (a pair of grip-sock soles), used until real photos exist.

python3 tools/maimai_art.py   ->  images/bg2-mm-wide.webp, bg2-mm-narrow.webp
"""
import math, pathlib
import cairocffi as cairo
import numpy as np
from PIL import Image, ImageFilter

OUT = pathlib.Path(__file__).resolve().parent.parent / "images"
rng = np.random.default_rng(7)

# sole outline, toe at the top, unit space about 0..1 wide and 0..2.7 tall (left foot)
PTS = [(.50, .02), (.74, .08), (.91, .30), (.96, .62), (.90, 1.00), (.80, 1.40), (.77, 1.80),
       (.78, 2.20), (.70, 2.52), (.50, 2.66), (.30, 2.54), (.20, 2.22), (.19, 1.85), (.14, 1.45),
       (.05, 1.02), (.03, .62), (.11, .28), (.27, .08)]

def outline(c, inset=0.0):
    cx, cy = .5, 1.3
    p = [(cx + (x - cx) * (1 - inset * 2), cy + (y - cy) * (1 - inset * .75)) for x, y in PTS]
    n = len(p)
    c.new_path(); c.move_to(*p[0])
    for i in range(n):
        a, b, d, e = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
        c.curve_to(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6,
                   d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, *d)
    c.close_path()

def place(c, x, y, s, rot, flip):
    c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s); c.translate(-.5, -1.33)

def sole(c, x, y, s, rot, flip):
    c.save(); place(c, x, y, s, rot, flip)
    outline(c); c.set_source_rgb(.985, .985, .99); c.fill()
    # rib lines in the knit
    outline(c); c.clip(); c.set_line_width(.004); c.set_source_rgba(.45, .45, .52, .13)
    for i in range(0, 60):
        c.move_to(i * .018, 0); c.line_to(i * .018, 2.8); c.stroke()
    c.restore()
    # grips
    c.save(); place(c, x, y, s, rot, flip)
    step, r = .118, .036
    outline(c, .065); path = c.copy_path()
    for row in range(0, 32):
        yy = .06 + row * step * .866
        for col in range(-1, 10):
            xx = col * step + (step / 2 if row % 2 else 0)
            c.new_path(); c.append_path(path)
            if not c.in_fill(xx, yy): continue
            c.new_path(); c.arc(xx, yy, r, 0, math.tau); c.set_source_rgb(*ACC); c.fill()
    c.restore()

ACC = (0x8E / 255, 0x5F / 255, 0x64 / 255)  # site accent

def blur_bg(w, h, seed):
    """soft out-of-focus field, same recipe as the other bg2 tiles: big blurred shapes + grain"""
    r = np.random.default_rng(seed)
    sw, sh = w // 8, h // 8
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, sw, sh); c = cairo.Context(s)
    c.set_source_rgb(.74, .68, .72); c.paint()
    cols = [(.72, .60, .63), (.62, .65, .71), (.82, .79, .81), (.54, .49, .54), (.72, .74, .79), (.77, .67, .69)]
    for i in range(16):
        x, y, q = r.uniform(-.1, 1.1) * sw, r.uniform(-.1, 1.1) * sh, r.uniform(.18, .42) * sh
        c.set_source_rgb(*cols[i % 6]); c.arc(x, y, q, 0, math.tau); c.fill()
    im = to_pil(s).filter(ImageFilter.GaussianBlur(sh * .10)).resize((w, h), Image.BICUBIC)
    g = r.normal(0, 3.2, (h, w, 1))
    return Image.fromarray(np.clip(np.asarray(im).astype("f4") + g, 0, 255).astype("u1"))

def to_pil(s):
    s.flush(); a = np.frombuffer(s.get_data(), "u1").reshape(s.get_height(), s.get_stride() // 4, 4)
    return Image.fromarray(a[:, :s.get_width(), 2::-1].copy())

def soles(w, h, s, gap, lean, base=None):
    """pair of soles on transparent, or composited with a soft shadow over base"""
    f = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(f)
    # toes point right: rotate a quarter turn, one above the other
    sole(c, w / 2 - s * .10, h / 2 - gap, s, math.pi / 2 - lean, False)
    sole(c, w / 2 + s * .10, h / 2 + gap, s, math.pi / 2 + lean, True)
    f.flush(); a = np.frombuffer(f.get_data(), "u1").reshape(h, w, 4).copy()
    al = a[..., 3:4].astype("f4"); rgb = np.where(al > 0, a[..., 2::-1] * 255.0 / np.maximum(al, 1), 0)
    fg = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al]).astype("u1"), "RGBA")
    sh = Image.new("L", (w, h), 0); sh.paste(fg.getchannel("A"), (0, int(h * .022)))
    sh = sh.filter(ImageFilter.GaussianBlur(h * .028)).point(lambda v: int(v * .34))
    out = base.copy().convert("RGB"); out.paste((40, 24, 34), (0, 0), sh); out.paste(fg, (0, 0), fg)
    return out

if __name__ == "__main__":
    soles(1664, 960, 322, 182, .05, blur_bg(1664, 960, 4)).save(OUT / "bg2-mm-wide.webp", quality=84)
    blur_bg(1088, 960, 11).save(OUT / "bg2-mm-narrow.webp", quality=80)

"""[solidcore] subway picture: the platform wall named a Toronto station, a city with no [solidcore] studio.
The name is painted out of the dark band; the band's own colour is carried across each letter, row by row, with its grain put back."""
import sys, numpy as np
from PIL import Image, ImageFilter
def unname(src, out, rows, spans, q):
    im = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    y0, y1 = rows
    rng = np.random.default_rng(7)
    for x0, x1 in spans:
        box = im[y0:y1 + 1, x0:x1 + 1]; lum = box.mean(axis=2)
        base = np.median(lum, axis=1, keepdims=True)                        # the band, row by row
        m = Image.fromarray(((lum > base + 16) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(11))   # letters and their soft rim
        m = np.asarray(m) > 0
        smooth = np.asarray(Image.fromarray(box.clip(0, 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(2))).astype(np.float32)
        fill = box.copy()
        for r in range(box.shape[0]):
            row = m[r]; xs = np.arange(row.size); ok = ~row
            if ok.sum() < 8: continue
            for c in range(3): fill[r, :, c] = np.interp(xs, xs[ok], smooth[r, ok, c])
        clean = box[~m]; grain = float(np.std(clean - smooth[~m]))
        fill += rng.normal(0, grain, fill.shape)
        box[m] = fill[m]
        im[y0:y1 + 1, x0:x1 + 1] = box
    Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(out, quality=q, method=6)
    print(out)
if __name__ == "__main__":
    I, O = sys.argv[1], sys.argv[2]
    unname(I + "sc8-subway.webp", O + "sc8-subway.webp", (246, 296), [(0, 345), (1566, 1876)], 86)
    unname(I + "sc8-subway-tall.webp", O + "sc8-subway-tall.webp", (155, 196), [(0, 210)], 86)

"""Film grade for the home hero photos (2026-12-23). Reads the ungraded photos from git (BASE), so re-running never stacks.
   python3 tools/grade_hero.py
Shared look: contrast -10, highlights -25, shadows +15, whites -10, blacks +8, saturation -8, vibrance -5, slightly warm, fine grain.
Per photo: exposure, warmth, saturation and hue-range trims, because the light differs in each."""
import io, subprocess, pathlib
import numpy as np, cv2
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = 'faa34d5'
# exp: brightness, warm: + warmer / - cooler, sat: extra saturation, trims: (hue centre 0-360, width, saturation multiplier)
UJI  = dict(exp=1.04, warm=.035, sat=.97, trims=[(95, 45, .72)])
SETS = {
  'hero-2': UJI, 'hero-2-focus': UJI,
  'hero-1': dict(exp=1.0, warm=.012, sat=.96, trims=[(95, 45, .78)]),
  'hero-4': dict(exp=1.03, warm=.022, sat=1.03, trims=[(44, 9, .86)]),
  'hero-5': dict(exp=1.07, warm=-.028, sat=.98, trims=[(47, 11, .52)]),
  'hero-6': dict(exp=1.06, warm=.03, sat=.90, trims=[(95, 50, .68), (10, 14, .78)]),
}
def load(rel):
    im = Image.open(io.BytesIO(subprocess.check_output(['git', 'show', f'{BASE}:{rel}'], cwd=ROOT)))
    return np.asarray(im.convert('RGBA' if im.mode == 'RGBA' else 'RGB'))
def grade(a, p, seed=7):
    if a.shape[2] == 4:  # keep transparency: the focus copy is see-through over the friend, flattening it paints him black
        return np.dstack([grade(a[..., :3], p, seed), a[..., 3]])
    x = np.clip(a.astype(np.float32) / 255 * p['exp'], 0, 1)
    x *= np.array([1 + p['warm'], 1, 1 - p['warm']], np.float32)
    L = np.clip(x @ np.array([.2126, .7152, .0722], np.float32), 0, 1)
    T = L + .055 * 4 * L * (1 - L) ** 3 - .055 * np.clip((L - .5) / .5, 0, 1) ** 1.5   # shadows up, highlights down
    T = .5 + (T - .5) * .95                                                            # contrast
    T = .022 + T * .955                                                                # lifted blacks, softer whites
    x = T[..., None] + (x - L[..., None]) * (T / np.maximum(L, .06))[..., None].clip(.7, 1.25)
    x = np.clip(x, 0, 1)
    hsv = cv2.cvtColor(x, cv2.COLOR_RGB2HSV); h, s = hsv[..., 0], hsv[..., 1]
    m = .92 * p['sat'] * (1 - .05 * (1 - s))
    for c, w, k in p['trims']:
        d = np.abs((h - c + 180) % 360 - 180)
        m = m * (1 - (1 - k) * np.exp(-(d / w) ** 2))
    g = x @ np.array([.2126, .7152, .0722], np.float32)
    x = g[..., None] + (x - g[..., None]) * m[..., None]
    rng = np.random.default_rng(seed); H, W = g.shape
    k = W / 1400
    n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), max(.5, .8 * k)); n /= n.std()
    x += (n * .011 * (1 - .5 * np.abs(2 * g - 1)))[..., None]
    return (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)
def save(img, rel, cap=200_000):
    for q in range(84, 40, -3):
        b = io.BytesIO(); Image.fromarray(img).save(b, 'WEBP', quality=q, method=6)
        if b.tell() <= cap: break
    (ROOT / rel).write_bytes(b.getvalue()); print(rel, img.shape[1::-1], 'q', q, b.tell() // 1000, 'kB')
if __name__ == '__main__':
    for name, p in SETS.items():
        for w in ((900, 1400) if 'focus' in name else (900, 2000)):
            rel = f'images/{name}-{w}.webp'; save(grade(load(rel), p), rel)
    save(grade(load('images/intro/day-uji.webp'), UJI), 'images/intro/day-uji.webp', 120_000)

# Puts the [solidcore] artwork into real photos. python3 scenes.py <photo folder> <cutout folder> <poster folder> <out folder>
import sys
import cv2
import numpy as np

P, C, A, O = [a.rstrip('/') + '/' for a in sys.argv[1:5]]
BLUE = np.array([255, 108, 3], float)


def warp(art, quad, shape):
    h, w = art.shape[:2]
    m = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad))
    size = (shape[1], shape[0])
    a = cv2.warpPerspective(art, m, size, flags=cv2.INTER_AREA).astype(float)
    k = cv2.warpPerspective(np.full((h, w), 255, np.uint8), m, size, flags=cv2.INTER_LINEAR) / 255.
    return a, k[..., None]


def noise(im, s=3):
    return im + np.random.default_rng(3).normal(0, s, im.shape[:2])[..., None]


def save(n, im):
    cv2.imwrite(O + n, np.clip(im, 0, 255).astype(np.uint8))


# billboard
ph = cv2.imread(P + 'led.jpg').astype(float)
art = cv2.resize(cv2.imread(A + 'led.png'), (2100, 989), interpolation=cv2.INTER_AREA)
a, k = warp(art, [[592, 803], [2452, 179], [2594, 1172], [490, 1697]], ph.shape)
grid = cv2.cvtColor(ph.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(float)
grid = np.clip(grid / cv2.GaussianBlur(grid, (0, 0), 14), .9, 1.1)[..., None]
grid[850:1100, 1650:1900] = 1
grid[300:500, 2100:2350] = 1
save('board.png', ph * (1 - k) + noise(a * .93 + 14, 3) * grid * k)

# subway: the car becomes the studio. Seats turn brand blue, yellow rails turn steel, the numbered mat runs down the aisle.
ph = cv2.imread(P + 'car.jpg')
hsv = cv2.cvtColor(ph, cv2.COLOR_BGR2HSV).astype(int)
hh, ww = ph.shape[:2]
warm = ((hsv[..., 0] < 32) & (hsv[..., 1] > 105) & (hsv[..., 2] > 60)).astype(np.uint8)
warm[:520] = 0
warm = cv2.morphologyEx(warm, cv2.MORPH_CLOSE, np.ones((5, 5)))
seats = np.zeros_like(warm)
for q in ([[640, 868], [1140, 660], [1190, 570], [1300, 555], [1440, 520], [1440, 820], [1110, 1110], [1030, 1240], [740, 1240]],
          [[1580, 520], [1700, 555], [1840, 570], [1890, 660], [2390, 868], [2330, 1260], [1960, 1260], [1700, 960], [1600, 760]],
          [[0, 1640], [120, 1640], [140, 1880], [600, 1880], [600, 2000], [0, 2000]],
          [[3000, 1660], [2900, 1660], [2860, 1880], [2380, 1930], [2380, 2000], [3000, 2000]]):
    cv2.fillPoly(seats, [np.array(q)], 1)
seats &= warm
seats = cv2.morphologyEx(seats, cv2.MORPH_OPEN, np.ones((5, 5)))
lum = ph.max(2).astype(float) / 255
white = ph.min(2).astype(float) / 255
k = cv2.GaussianBlur(seats.astype(np.float32), (0, 0), 1.2)[..., None]
base = BLUE * np.clip(lum / .92, 0, 1.05)[..., None] ** 1.5 + 255 * np.clip((white - .28) / .6, 0, 1)[..., None]
grey = ph.astype(float).mean(2, keepdims=True) * np.array([1.04, 1.0, .97])
w = cv2.GaussianBlur(((hsv[..., 0] < 34) & (hsv[..., 1] > 60)).astype(np.float32), (0, 0), 2)[..., None]
ph = grey + (ph - grey) * (.22 * (1 - w))
ph = ph * (1 - k) + base * k
vx, vy = 1509, 404
edge = lambda y, s: [vx + s * 869 * (y - vy) / 1586., y]
a, k = warp(cv2.imread(A + 'mat-floor.png'), [edge(850, -1), edge(850, 1), edge(1940, 1), edge(1940, -1)], ph.shape)
lum = cv2.cvtColor(np.clip(ph, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(float)
light = cv2.GaussianBlur(lum, (0, 0), 45)
tex = np.clip(lum / light, .6, 1.5)
shade = np.clip(light / 100., .7, 1.1) * (1 + (tex - 1) * .45)
k[850:1262, 1490:1527] = 0
cv2.ellipse(k, (1508, 1268), (27, 13), 0, 0, 360, 0, -1)
k = cv2.GaussianBlur(k, (0, 0), 1.1)[..., None] * .96
edge = cv2.GaussianBlur(k, (0, 0), 7).reshape(k.shape) * (1 - k)          # the mat has a little thickness
ph = ph * (1 - .75 * edge.reshape(ph.shape[0], ph.shape[1], 1))
save('car.png', ph * (1 - k) + a * shade[..., None] * k)

# bus stop
ph = cv2.imread(P + 'stop.jpg').astype(float)
art = cv2.imread(A + 'torso.png')
art = art[95:2400]
a, k = warp(art, [[1124, 1464], [1866, 1464], [1872, 2529], [1119, 2529]], ph.shape)
lum = ph.mean(2)
glass = np.zeros(lum.shape, np.float32)
cv2.fillPoly(glass, [np.array([[1950, 1400], [2960, 1300], [2960, 2720], [1950, 2430]])], 1)
glass *= np.clip((lum - 90) / 90, 0, 1)
low = np.zeros(lum.shape, np.float32)
cv2.fillPoly(low, [np.array([[1990, 2330], [2420, 2330], [2420, 2590], [2140, 2495], [1990, 2415]])], 1)
glass = np.maximum(glass * (1 - low), low * np.clip((lum - 100) / 50, 0, 1))
ph[1424:1459, 1400:1640] = ph[1424:1459, 1300:1301]
g = cv2.GaussianBlur(glass, (0, 0), 3)[..., None]
ph = ph * (1 - g) + (lum[..., None] / 255. * BLUE * .5) * g
near = np.zeros(lum.shape, np.float32)
near[2350:, 900:] = 1
near = cv2.GaussianBlur(near, (0, 0), 120)[..., None] * .35
ph = ph * (1 - near) + ph.mean(2, keepdims=True) * np.array([1.35, .95, .72]) * near
glow = cv2.GaussianBlur(a * k, (0, 0), 60) * .3
save('stop.png', (ph + glow) * (1 - k) + noise(np.clip(a * 1.08 + 8, 0, 255), 4) * k)

# opening: the same wall, painted brand blue. The page shows it only through bracket shapes.
ph = cv2.imread(C + 'arms.jpg').astype(float)
cut = cv2.imread(C + 'arms.png', -1)
m = cv2.dilate(cut[..., 3], np.ones((25, 25)))
wall = cv2.inpaint(cv2.resize(ph.astype(np.uint8), None, fx=.25, fy=.25), cv2.resize(m, None, fx=.25, fy=.25), 5, cv2.INPAINT_TELEA)
wall = cv2.resize(wall, (ph.shape[1], ph.shape[0]), interpolation=cv2.INTER_CUBIC).mean(2)
keep = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 6)
wall = wall * keep + ph.mean(2) * (1 - keep)
save('open-blue.png', BLUE * np.clip(wall / 128., .42, 1.12)[..., None])
save('open.png', ph)

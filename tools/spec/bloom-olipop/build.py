"""Builds the Bloom spec: work/bloom-spec/index.html and assets/Bloom-Spec-Daniel-Kang.pdf.
Run: python3 tools/spec/bloom-olipop/build.py && node tools/spec/bloom-olipop/deck.js && python3 tools/bust.py
Images in images/bloom-*.webp come from scenes/art.py and scenes/comp.py. Styles: css/bloom.css."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
P = R/'work/bloom-spec/index.html'
CREDIT = ('Street photos, edited: “billboard” by <a href="https://www.flickr.com/photos/thure/1583199329">Thure Johnson</a>, “Life Really Is This” by <a href="https://www.flickr.com/photos/willow-monk/207686572">John</a>, '
          '“La Vida de Pi” by <a href="https://www.flickr.com/photos/gonmi/8937823882">Nacho</a>, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>')
PLAN = [('pk', 'Shirley You Jest', 'Shirley Temple', 'January 11', ['Billboards', 'Instagram post', 'Paid Stories']),
        ('mg', 'Plus One', 'Raspberry Lemonade', 'January 25', ['Bus stops near campuses', 'Instagram post', 'Paid Stories']),
        ('gr', 'Three’s Company', 'All three flavors', 'February 8', ['Billboards', 'Instagram post', 'Paid Stories'])]
FACTS = [('Who', 'Women 18 to 30'), ('Where to buy', 'Walmart, through the Stories button'), ('What to measure', 'Store-locator taps, saves and first-time buyers')]
ALT = {1: 'Shirley You Jest: a Shirley Temple Bloom Pop can beside a tall drink with two cherries, on pink',
       2: 'Plus One: two Raspberry Lemonade Bloom Pop cans on magenta. Raspberry Lemonade. 3g sugar.',
       3: 'Three’s Company: Raspberry Lemonade, Shirley Temple and Classic Orange cans on green. 3 to 4g sugar.'}
def build(b, deck=False):
    """b = path prefix back to the site root"""
    img = lambda n, alt, w, h, x='': f'<img src="{b}images/{n}.webp" alt="{alt}" width="{w}" height="{h}"{x}>'
    big = lambda n, alt, w, h: img(n, alt, w, h) if deck else img(n, alt, w, h, f' srcset="{b}images/{n}-1100.webp 1100w, {b}images/{n}.webp {w}w" sizes="100vw" loading="lazy"')
    lz = '' if deck else ' loading="lazy"'
    logo = f'<img class="lg" src="{b}images/bloom-logo-cream.svg" alt="Bloom" width="792" height="288">'
    plan = ''.join(f'<li class="{c}"><h2>{t.replace('Shirley ','Shirley<br>')}</h2><p class="f">{f}</p><p class="d">{d}</p><ul>{"".join(f"<li>{x}</li>" for x in w)}</ul></li>' for c, t, f, d, w in PLAN)
    facts = ''.join(f'<div><dt>{a}</dt><dd>{x}</dd></div>' for a, x in FACTS)
    row = lambda k, w, h: ''.join(f'<li>{img(f"bloom-{k}-{i}", ALT[i], w, h, lz)}</li>' for i in (1, 2, 3))
    tab = '' if deck else ' tabindex="0"'
    out = '' if deck else f'<a href="{b}assets/Bloom-Spec-Daniel-Kang.pdf?v=3" target="_blank" rel="noopener">deck (PDF) ↗</a>'
    return [
        f'<section class="s hero pk"><h1>Shirley<br>You Jest</h1>{img("bloom-shirley", "Shirley Temple Bloom Pop can beside a tall drink with two cherries", *SZ["bloom-shirley"])}{logo}</section>',
        f'<section class="s full">{big("bloom-billboard", "Pink Bloom billboard: Shirley You Jest", 2200, 1289)}</section>',
        f'<section class="s row posts cr" aria-label="Instagram posts"{tab}><ul>{row("post", 900, 1125)}</ul></section>',
        f'<section class="s stop mg"><div class="ph">{big("bloom-stop", "Bus stop ad: Plus One, Raspberry Lemonade, 3g sugar", 1600, 1566)}</div><div class="po">{img("bloom-post-2", ALT[2], 900, 1125, lz)}</div></section>',
        f'<section class="s full">{big("bloom-three", "Green Bloom billboard: Three’s Company, 3 to 4g sugar", 2160, 1450)}</section>',
        f'<section class="s row stories or" aria-label="Paid Instagram Stories"{tab}><ul>{row("story", 720, 1280)}</ul></section>',
        f'<section class="s plan" aria-label="Plan"><ol>{plan}</ol><dl>{facts}</dl></section>',
        f'<section class="s end gr">{logo}{img("bloom-cans", "Raspberry Lemonade, Shirley Temple and Classic Orange Bloom Pop cans", *SZ["bloom-cans"], lz)}<p class="cd">{out}<span>{CREDIT}</span></p></section>',
    ]
from PIL import Image
SZ = {n: Image.open(R/f'images/{n}.webp').size for n in ('bloom-shirley', 'bloom-cans')}
T, D = 'Bloom Pop campaign spec', 'A spec campaign for Bloom Pop: billboards, bus stops, Instagram posts and paid Stories.'
if __name__ == '__main__':
    h = P.read_text().split('<body', 1)[0]
    h = re.sub(r'<title>.*?</title>', f'<title>{T} — Daniel Kang</title>', h, flags=re.S)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m[1]+D, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1]+T+' – Daniel Kang', h)
    h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m[1]+'Pink Bloom billboard: Shirley You Jest', h)
    h = re.sub(r'https://hidanielkang\.com/images/og-[\w-]+\.jpg\?v=\w+', 'https://hidanielkang.com/images/og-bloom.jpg?v=1', h)
    h = re.sub(r'<html[^>]*>', '<html lang="en">', h)
    h = re.sub(r'<link rel="preload" href="../../fonts/(?:heros|geist)[^>]*>\n', '', h)
    h = re.sub(r'<link rel="stylesheet" href="../../css/(?:site|spec)\.css[^>]*>\n', '', h)
    if 'css/bloom.css' not in h: h = h.replace('<script>', '<link rel="stylesheet" href="../../css/bloom.css?v=0">\n<script>', 1)
    P.write_text(h+'<body>\n<a class="skip" href="#main">Skip to main content</a>\n<nav class="top" aria-label="Page"><a href="../../#work">← Work</a><a href="../../assets/Daniel-Kang-Resume.pdf?v=17" target="_blank" rel="noopener">résumé ↗</a></nav>\n<main id="main">\n'+'\n'.join(build('../../'))+'\n</main>\n</body>\n</html>\n')
    def jpg(m):   # webp would be stored uncompressed in the PDF
        im = Image.open(R/m[1]); o = f'/tmp/bloom-{pathlib.Path(m[1]).stem}.jpg'
        if im.mode == 'RGBA': c = Image.new('RGB', im.size, '#F391B6' if 'shirley' in m[1] else '#0F5A2F'); c.paste(im, (0, 0), im); im = c
        im.convert('RGB').save(o, quality=92, subsampling=0); return f'src="file://{o}"'
    pathlib.Path('/tmp/bloom-deck.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{T} · Daniel Kang</title><base href="file://{R}/"><link rel="stylesheet" href="css/bloom.css"><body class="deck"><main>{re.sub(r'src="(images/[^"]+[.]webp)"', jpg, "".join(build("", True)))}</main></body></html>')

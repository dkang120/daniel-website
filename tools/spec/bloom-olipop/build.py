"""Builds the Bloom spec: work/bloom-spec/index.html and assets/Bloom-Spec-Daniel-Kang.pdf.
Run: python3 tools/spec/bloom-olipop/build.py && node tools/spec/bloom-olipop/deck.js && python3 tools/bust.py
Images in images/bloom-*.webp come from pool/images.py, which reads pool/final. Styles: css/bloom.css."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
P = R/'work/bloom-spec/index.html'
CREDIT = ('Photos, edited: “Life Really Is This” by <a href="https://www.flickr.com/photos/willow-monk/207686572">John</a>, '
          '“La Vida de Pi” by Nacho, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>. Pool photos from <a href="https://www.pexels.com/license/">Pexels</a>.')
PLAN = [('Shirley You Jest', 'May 28', ['The pool', 'Billboards', 'Bus stops']),
        ('Plus One', 'June 11', ['Bloom towels', 'Instagram posts']),
        ('Three’s Company', 'June 25', ['Billboards', 'Paid Stories'])]
MV = {'above-m': '?v=2', 'eye-m': '?v=2'}  # phone files remade smaller Dec 31; raise when a file changes, the site's cache keeps old ones for hours
FACTS = [('Who', 'Women 18 to 30'), ('Where to buy', 'Walmart, through the Stories button'), ('What to measure', 'Store-locator taps, saves and first-time buyers')]
def build(b, deck=False):
    """b = path prefix back to the site root. The deck uses the full-quality art, the page the WebP."""
    def pic(n, alt, m=None, lazy=True, x=''):
        if deck:
            f = F/f'{n}.jpg'; im = Image.open(f if f.exists() else R/f'images/bloom-{n}.webp').convert('RGB'); im.thumbnail((2300, 2300)); o = f'/tmp/bloom-{n}.jpg'; im.save(o, quality=86)
            return f'<img src="file://{o}" alt="{alt}">'
        w, h = Image.open(R/f'images/bloom-{n}.webp').size
        im = f'<img src="{b}images/bloom-{n}.webp" alt="{alt}" width="{w}" height="{h}"{' loading="lazy"' if lazy else ' fetchpriority="high"'}>'
        return f'<picture><source media="(max-width:760px)" srcset="{b}images/bloom-{m}.webp{MV.get(m, "")}">{im}</picture>' if m else im
    plan = ''.join(f'<li><h2>{t.replace('Shirley ','Shirley<br>').replace(' Company','<br>Company')}</h2><p class="d">{d}</p><ul>{"".join(f"<li>{x}</li>" for x in w)}</ul></li>' for t, d, w in PLAN)
    facts = ''.join(f'<div><dt>{a}</dt><dd>{x}</dd></div>' for a, x in FACTS)
    tab = '' if deck else ' tabindex="0"'
    out = '' if deck else f'<a href="{b}assets/Bloom-Spec-Daniel-Kang.pdf?v=4" target="_blank" rel="noopener">deck (PDF) ↗</a>'
    return [
        f'<section class="s full a"><h1 class="vh">Bloom: Shirley You Jest</h1>{pic("above", "A round hotel pool from above, filled with pink Shirley Temple, with two giant cherries, a striped straw and Bloom towels on the loungers", "above-m", False)}</section>',
        f'<section class="s full e">{pic("eye", "The pink pool at eye level: two giant cherry floats, one printed Bloom, and a striped straw taller than the hotel", "eye-m")}</section>',
        f'<section class="s stop"><div class="ph">{pic("stop", "Bus stop ad: Shirley You Jest")}</div><div class="po">{pic("poster", "Poster: a Shirley Temple Bloom Pop can and two cherries in pink pool water. Shirley You Jest")}</div></section>',
        f'<section class="s full b">{pic("billboard", "Billboard against a blue sky: Shirley You Jest, with a Bloom Pop can and cherries in pink water", "billboard-m")}</section>',
        f'<section class="s row posts" aria-label="Instagram posts"{tab}><ul><li>{pic("cherry", "Instagram post: the Bloom cherry float")}</li><li>{pic("plus", "Instagram post: Plus One, two loungers with Bloom towels beside the pink pool")}</li><li>{pic("pool", "Instagram post: the pool from above")}</li></ul></section>',
        f'<section class="s full t">{pic("three", "Three’s Company: Shirley Temple, Raspberry Lemonade and Classic Orange cans floating in the pink water", "three-m")}</section>',
        f'<section class="s plan" aria-label="Plan"><img class="lg" src="{b}images/bloom-logo-cream.svg" alt="Bloom" width="792" height="288"><ol>{plan}</ol><dl>{facts}</dl><p class="cd">{out}<span>{CREDIT}</span></p></section>',
    ]
from PIL import Image
F = pathlib.Path(__file__).parent/'pool/final'
T, D = 'Bloom Pop campaign spec', 'A spec campaign for Bloom Pop: a hotel pool, billboards, bus stops and Instagram.'
if __name__ == '__main__':
    h = P.read_text().split('<body', 1)[0]
    h = re.sub(r'<title>.*?</title>', f'<title>{T} — Daniel Kang</title>', h, flags=re.S)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m[1]+D, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1]+T+' – Daniel Kang', h)
    h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m[1]+'A round hotel pool turned into a giant pink Shirley Temple', h)
    h = re.sub(r'https://hidanielkang\.com/images/og-[\w-]+\.jpg\?v=\w+', 'https://hidanielkang.com/images/og-bloom.jpg?v=2', h)
    h = re.sub(r'<html[^>]*>', '<html lang="en">', h)
    h = re.sub(r'<link rel="preload" href="../../fonts/(?:heros|geist)[^>]*>\n', '', h)
    h = re.sub(r'<link rel="stylesheet" href="../../css/(?:site|spec)\.css[^>]*>\n', '', h)
    if 'css/bloom.css' not in h: h = h.replace('<script>', '<link rel="stylesheet" href="../../css/bloom.css?v=0">\n<script>', 1)
    P.write_text(h+'<body>\n<a class="skip" href="#main">Skip to main content</a>\n<nav class="top" aria-label="Page"><a href="../../#work">← Work</a><p>Spec by Daniel Kang</p><a href="../../assets/Daniel-Kang-Resume.pdf?v=23" target="_blank" rel="noopener">résumé ↗</a></nav>\n<main id="main">\n'+'\n'.join(build('../../'))+'\n</main>\n</body>\n</html>\n')
    pathlib.Path('/tmp/bloom-deck.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{T} · Daniel Kang</title><base href="file://{R}/"><link rel="stylesheet" href="css/bloom.css"><body class="deck"><main>{"".join(build("", True))}</main></body></html>')

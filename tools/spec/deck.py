"""Builds assets/Bloom-Spec-Daniel-Kang.pdf (16:9 slides) from the sections in bloom.py.
Run: python3 tools/spec/deck.py [out.pdf]   (needs playwright, pikepdf and chromium)"""
import os, pathlib, re, sys
from PIL import Image
from playwright.sync_api import sync_playwright
import pikepdf
from bloom import SECTIONS, R
out = sys.argv[1] if len(sys.argv) > 1 else str(R/'assets/Bloom-Spec-Daniel-Kang.pdf')
css = '''@page{size:1440px 810px;margin:0}*{box-sizing:border-box}html,body{margin:0;-webkit-print-color-adjust:exact}*{animation:none!important;transition:none!important}
main>*{position:relative;width:1440px;height:810px!important;min-height:0!important;overflow:hidden!important;break-after:page}main>*:last-child{break-after:auto}'''
body = ''.join(SECTIONS).replace('@TOP@','').replace('../../','').replace(' loading="lazy"','')
def small(m):   # webp would be stored uncompressed in the PDF: use JPEGs, and smaller cut-outs
    src = R/m[1]; o = pathlib.Path('/tmp')/('bp-'+src.stem+('.png' if 'can-' in m[1] else '.jpg')); im = Image.open(src)
    if 'can-' in m[1]: im.resize((420, 816), Image.LANCZOS).save(o)
    else: im.convert('RGB').save(o, quality=86)
    return f'src="file://{o}"'
body = re.sub(r'src="(images/bloom/[^"?]+)[^"]*"', small, body)
i = body.rindex('</section>'); body = body[:i]+'<a href="https://hidanielkang.com">hidanielkang.com</a>'+body[i:]
h = f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Pour Decisions: a Bloom Pop spec · Daniel Kang</title><base href="file://{R}/"><link rel="stylesheet" href="css/spec.css"><link rel="stylesheet" href="css/bloom.css"><style>{css}</style><body class="is-ey land ld-bl deck"><main class="bp">{body}</main></body></html>'
t = '/tmp/bloom-deck.html'; open(t,'w').write(h)
with sync_playwright() as p:
    x = '/opt/pw-browsers/chromium'; x = x if os.path.isfile(x) else '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
    b = p.chromium.launch(**({'executable_path': x} if os.path.exists(x) else {})); g = b.new_page(viewport={'width':1440,'height':810})
    g.goto('file://'+t); g.evaluate('document.fonts.ready'); g.wait_for_timeout(400)
    print('content bottoms (max 790):', g.evaluate("[...document.querySelectorAll('.s')].map(s=>Math.round(Math.max(...[...s.children].map(e=>e.getBoundingClientRect().bottom))-s.getBoundingClientRect().top))"))
    g.pdf(path=out, width='1440px', height='810px', print_background=True, prefer_css_page_size=True); b.close()
with pikepdf.open(out, allow_overwriting_input=True) as d:
    print(len(d.pages), 'slides')
    for q in d.pages:
        t = float(q.mediabox[3]); q.mediabox = [0,t-607.5,1080,t]; q.cropbox = q.mediabox
    d.save(out)

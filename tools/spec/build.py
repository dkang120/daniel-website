"""Builds the spec-work landing pages (work/solidcore, work/fieldnote; Bloom has its own file, bloom.py).
Run: python3 tools/spec/build.py && python3 tools/bust.py     Text lives here; the drawings live in art.py; styles in css/spec.css."""
import re, json, random, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from art import *
R = pathlib.Path(__file__).resolve().parents[2]
base = (R/'work/jc-in-me/index.html').read_text()
head, rest = base.split('<body', 1)
foot = rest[rest.index('<footer'):rest.index('</footer>')+9]
def page(slug, cls, title, desc, og, body, fonts, js=''):
    h = head
    h = re.sub(r'<title>.*?</title>', f'<title>{title} — Daniel Kang</title>', h, flags=re.S)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m[1]+desc, h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1]+title+' – Daniel Kang', h)
    h = re.sub(r'https://hidanielkang\.com/work/jc-in-me/', f'https://hidanielkang.com/work/{slug}/', h)
    h = re.sub(r'https://hidanielkang\.com/images/[\w.-]+\.(?:jpg|png)(\?v=\w+)?', f'https://hidanielkang.com/images/{og}', h)
    h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m[1]+title, h)
    h = re.sub(r'<link rel="preload" as="image"[^>]*>\n?', '', h)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', h, flags=re.S)
    h = re.sub(r'(<link rel="stylesheet" href="\.\./\.\./css/site\.css[^>]*>)', r'\1\n<link rel="stylesheet" href="../../css/spec.css?v=0">', h)
    h = h.replace('<link rel="preload" href="../../fonts/heros-regular', ''.join(f'<link rel="preload" href="../../fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>\n' for f in fonts)+'<link rel="preload" href="../../fonts/heros-regular', 1)
    s = h+f'<body class="is-inner is-ey land {cls}">\n<a class="skip-link" href="#main">Skip to main content</a>\n'+body+'\n'+foot+'''
<script src="../../js/main.js?v=0" defer></script>
<script src="../../js/motion.js?v=0" data-lenis="../../js/vendor/lenis.min.js?v=1.3.30" defer></script>
<script src="../../js/return.js?v=0" defer></script>
'''+js+'</body>\n</html>\n'
    d = R/'work'/slug; d.mkdir(exist_ok=True); (d/'index.html').write_text(s)
top = '<nav class="ld-top" aria-label="Page"><a href="../../#work">← Work</a><a href="../../assets/Daniel-Kang-Resume.pdf?v=15" target="_blank" rel="noopener">résumé ↗</a></nav>'

# Bloom is built by tools/spec/bloom.py

# ---------------- [solidcore] ----------------
f = json.load(open(R/'tools/spec/plank.json'))
paths = ''.join(f'<path d="{d}"/>' for d in f[:4])
gh = ''.join(f'<g class="gh"><g transform="{g.split("|")[0]}" opacity="{g.split("|")[1]}">{paths}</g></g>' for g in f[4:])
fig = f'''<svg class="sc-hero__fig" viewBox="0 560 1000 600" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><defs><radialGradient id="gl" cx=".56" cy=".55" r=".5"><stop offset="0" stop-color="#5aa4ff"/><stop offset=".36" stop-color="#006bff"/><stop offset=".62" stop-color="#006bff" stop-opacity=".5"/><stop offset=".84" stop-color="#006bff" stop-opacity=".12"/><stop offset="1" stop-color="#006bff" stop-opacity="0"/></radialGradient></defs><ellipse cx="560" cy="860" rx="760" ry="400" fill="url(#gl)"/><g fill="none" stroke="#cfe4ff" stroke-width="2.4">{gh}</g><g fill="#000">{paths}</g><rect x="-600" y="1085" width="2200" height="200"/><rect x="-600" y="1085" width="2200" height="3" fill="#2f86ff"/></svg>'''
po = [('shake','You’re going to shake','A black silhouette holding a plank in front of blue light, its outline shaking. Headline: You’re going to shake.'),('hold','Hold','The word HOLD on electric blue, torn through the middle where the letters break into static. Even when it does this.'),('stayed','You stayed','Two glowing blue brackets drawn as shake lines, calming to straight at the bottom, around the words You stayed.')]
sc = f'''<main id="main">
<header class="sc-hero">{top}<h1 class="sc-d">Proof <br>of shake</h1>{fig}<p class="sc-hero__sub"><span>A poster concept for [solidcore]</span><span>Independent spec by Daniel Kang, 2026</span></p></header>
<section class="sc-say"><h2 class="sc-d">The shake is the best part. So I made it the ad.</h2><p>In a [solidcore] class, your muscles shake when they’re working. These three posters follow that moment: before it starts, while you’re in it, and after you didn’t quit.</p></section>
<section class="sc-po" aria-label="The posters">{''.join(f'<figure><img src="../../images/sc-{k}.webp" alt="{a}" width="1300" height="1950" loading="lazy" decoding="async"><figcaption><span>{n}</span><span>{i} / 3</span></figcaption></figure>' for i,(k,n,a) in enumerate(po,1))}</section>
<figure class="sc-big"><img src="../../images/sc-hold.webp" alt="Close-up of the torn middle of the Hold poster" width="1300" height="1950" loading="lazy" decoding="async"></figure>
<p class="sc-note">Independent, uncommissioned concept. Not affiliated with [solidcore]. “Stronger for it” is their platform line.</p>
<a class="ld-next ld-next--bl" href="../bloom-spec/"><span>Next</span><b>Pour Decisions.</b></a>
</main>'''
page('solidcore','ld-sc','Proof of Shake: a [solidcore] poster concept','Proof of Shake: three posters for [solidcore] about the moment your muscles start to shake. An independent, uncommissioned concept.','og-spec.jpg?v=1',sc,['bebas-neue'])

# ---------------- Fieldnote: new opening, same sections ----------------
src = R/'tools/spec/fieldnote-sections.html'
if not src.exists():
    old = (R/'work/fieldnote/index.html').read_text()
    m = old[old.index('</header>\n<section', old.index('fn-open'))+10:old.index('</main>')]
    src.write_text(re.sub(r'<p class="cx__next">.*?</p>', '', m, flags=re.S))
sec = src.read_text()
sec = re.sub(r'<section class="cx__s"><div class="cx__hd"><h2 class="cx__h">The lineup</h2>', '<section class="cx__s"><div class="cx__hd"><h2 class="cx__h">Four scents</h2>', sec, count=1)
sec = re.sub(r'<div class="cx__r cx__v"><img src="../../images/fn-lineup.webp"[^>]*></div>\n?', '', sec, count=1)
fn = f'''<main id="main">
<header class="fl-hero">{top}<div class="fl-hero__t"><h1>Fieldnote.</h1><p class="fl-i">Filled to order. Made personal.</p><p>A cologne for college students who want something of their own. Each bottle is mixed the day it’s ordered and labeled with the buyer’s name, city and date.</p></div><div class="fl-hero__p"><img src="../../images/fn-bottle.webp" alt="A frosted Fieldnote bottle labeled Fig Study, made for Avery M., Los Angeles, CA, 14 Oct 2026" width="1100" height="1575" fetchpriority="high"></div></header>
<figure class="fl-wide"><img src="../../images/fn-lineup.webp" alt="Six Fieldnote bottles in a row, from pale citrus to deep amber" width="1920" height="769" loading="lazy" decoding="async"></figure>
<div class="cx cx--fn">{sec}</div>
<a class="ld-next ld-next--sc" href="../solidcore/" style="margin-top:96px"><span>Next</span><b>[solidcore]</b></a>
</main>'''
page('fieldnote','ld-fn','Fieldnote: a personal fragrance concept','Fieldnote is a personal cologne concept: each bottle mixed the day it’s ordered and labeled with the buyer’s name, city and date.','case-fieldnote-og.jpg',fn,[])
print('built')

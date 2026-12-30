"""Builds two spec-work landing pages (work/solidcore, work/fieldnote; Bloom is in bloom-olipop/).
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

# ---------------- Bloom ----------------
dr = D()
def pic(k, cls=''): return f'<svg class="{cls}" viewBox="0 0 240 320" aria-hidden="true">{dr[k]}</svg>'
def fr(k, x, y, w, r=0): return f'<span class="fr" style="left:{x};top:{y};width:{w};rotate:{r}deg">{svg(k)}</span>'
random.seed(6)
bub = ''.join(f'<i class="bub{" bub--f" if i%3==0 else ""}" style="left:{(random.uniform(24,76) if i%2 else random.choice([random.uniform(2,20),random.uniform(80,97)])):.1f}%;width:{(z:=random.choice([8,12,18,28,40]))}px;height:{z}px;animation-duration:{random.uniform(8,17):.1f}s;animation-delay:-{random.uniform(0,16):.1f}s"></i>' for i in range(22))
menu = [('dirty','#ff0088','Dirty Shirley','Shirley Temple','Lime, 3 cherries, pebble ice.'),('fizz',MINT,'Raspberry Fizz','Raspberry Lemon','Frozen raspberries, mint.'),('cream',Y,'Creamsicle','Orange','A splash of vanilla oat milk.'),
        ('office',G,'Office Shirley','Shirley Temple','Over ice, lemon twist, in a coupe.'),('spritz','#ff5cae','Spritz-ish','Orange','Soda water, orange wheel.'),('mule',L,'Berry Mule','Raspberry Lemon','Fresh ginger, lime.')]
mh = ''.join(f'<li><div class="bl-arch" style="background:{c}">{pic(k)}</div><h3 class="bl-d">{n}</h3><span class="bl-tag">{f}</span><p>{t}</p></li>' for k,c,n,f,t in menu)
def phone(label, slides, cap):
    s = ''
    for i,(bg,fg,kind,a,b) in enumerate(slides):
        inner = f'<em>{a}</em>' if not kind else f'<b class="bl-d">{a}</b>{pic(kind)}<i>{b}</i>'
        s += f'<span class="bl-sl{" is-on" if i==0 else ""}" style="background:{bg};color:{fg}">{inner}</span>'
    return f'<figure><button class="bl-ph" type="button" aria-label="{label}: next slide">{s}<span class="bl-ph__k">Mockup</span><span class="bl-ph__n" aria-hidden="true">'+''.join(f'<span{" class=on" if i==0 else ""}></span>' for i in range(5))+f'</span></button><figcaption>{cap}</figcaption></figure>'
ph1 = phone('Slideshow for students',[(M,'#fff','','dry january mocktails for college girls on a budget',''),(P,G,'dirty','Dirty Shirley','Bloom Pop Shirley Temple, lime, 3 cherries, pebble ice'),(MINT,G,'fizz','Raspberry Fizz','Bloom Pop Raspberry Lemon, frozen raspberries, mint'),(Y,G,'cream','Creamsicle','Bloom Pop Orange, a splash of vanilla oat milk'),(G,'#fff','','save this for girls’ night. Bloom Pop is at Walmart','')],'For students, 18 to 24')
ph2 = phone('Slideshow for young professionals',[(G,'#fff','','5 mocktails i make instead of a $16 after-work drink',''),(MINT,G,'office','Office Shirley','Bloom Pop Shirley Temple over ice, lemon twist, in a coupe'),(M,'#fff','spritz','Spritz-ish','Bloom Pop Orange, soda water, orange wheel'),(P,G,'mule','Berry Mule','Bloom Pop Raspberry Lemon, fresh ginger, lime'),(Y,G,'','which one are you making friday? tell me below','')],'For young professionals, 22 to 30')
fruit = ['cherry','rasp','orange','lemon']
days = ''
for d in range(4,32):
    w=(d-4)//7; k=(d-4)%7
    if k==0: days+=f'<li class="bl-day bl-day--b">{d}<small>Brief</small></li>'
    elif k<4: days+=f'<li class="bl-day bl-day--p">{d}<small>Post</small>{svg(fruit[w])}</li>'
    elif k==4: days+=f'<li class="bl-day bl-day--r">{d}<small>Recap</small></li>'
    else: days+=f'<li class="bl-day">{d}</li>'
sun = f'<svg viewBox="0 0 200 200" aria-hidden="true">{star(100,100,100,76,16,Y)}</svg>'
goals = [('Organic views','10M across all slideshows'),('Save rate','Up 25%, week 1 to week 4'),('Creator post rate','90% of posts go live'),('Cost per save, paid','Falls every week'),('Walmart store-locator clicks','Set in week 1, then grow')]
bloom = SYMS+f'''
<main id="main">
<header class="bl-hero">{top}{bub}
{fr('orange','5vw','12svh','min(15vw,190px)',-8)}{fr('cherry','17vw','62svh','min(17vw,210px)',-6)}{fr('lime','-3vw','50svh','min(12vw,150px)')}{fr('rasp','75vw','58svh','min(14vw,170px)',10)}{fr('lemon','92vw','44svh','min(13vw,160px)')}{fr('mint','63vw','8svh','min(8vw,100px)',18)}
<h1 class="bl-d"><span>Pour</span><span>Decisions.</span></h1>
{pic('dirty','bl-hero__drink')}
<p class="bl-burst bl-d">{sun}<span>Dry<br>January</span></p>
<p class="bl-hero__sub">Dry January, but make it fizzy. A campaign for Bloom Pop, January 4 to 31, 2027.</p>
<p class="bl-hero__by">Independent spec by Daniel Kang<br>Not affiliated with Bloom Nutrition</p>
</header>
<section class="bl-say"><div class="bl-w"><h2 class="bl-d">In January, a lot of people want a drink {svg('cherry')} that isn’t alcohol. So make {svg('orange')} Bloom Pop the drink of Dry January.</h2>
<p>Bloom grows through small creators. Modash counted 43.1K sponsored posts in 12 months, and in 51.5% of partnerships the creator averaged under 1,000 views. So I built a format small creators can make well, quickly, every week, with nothing to film.</p></div></section>
<section class="bl-menu"><div class="bl-w"><div class="bl-hd"><h2 class="bl-d">The menu</h2><p>Six mocktails, each one built on a Bloom Pop flavor.</p></div><ul>{mh}</ul></div></section>
<section class="bl-play"><div class="bl-w"><div class="bl-play__t"><h2 class="bl-d">One format, two crowds.</h2><p>TikTok photo slideshows that look like a friend made them. The hook is slide 1, Bloom Pop shows up by slide 2, and the last slide asks for a save or a comment.</p></div>{ph1}{ph2}</div></section>
<section class="bl-cal"><div class="bl-w"><div class="bl-hd"><h2 class="bl-d">January, planned</h2><p>A new brief every Monday, three slideshows a week, and a Friday recap of what worked.</p></div>
<ol class="bl-wk" aria-hidden="true"><li>Mon</li><li>Tue</li><li>Wed</li><li>Thu</li><li>Fri</li><li>Sat</li><li>Sun</li></ol><ol aria-label="January 4 to 31, 2027">{days}</ol>
<ul class="bl-key"><li><i style="background:{Y}"></i>Brief</li><li><i style="background:{P}"></i>Post</li><li><i style="background:{M}"></i>Recap</li></ul>
<div class="bl-sum"><b class="bl-d">600</b><p>slideshows in four weeks. That’s 50 creators with 5K to 50K followers, posting three times a week.</p></div></div></section>
<section class="bl-paid"><div class="bl-w"><div class="bl-hd"><h2 class="bl-d">Pay for winners</h2><p>Only boost what already works on its own.</p></div><ul>
<li style="background:{M};color:#fff">{svg('cherry')}<h3 class="bl-d">Boost the winners</h3><p>After 72 hours, boost the top 10% of slideshows by save rate with TikTok Spark Ads.</p></li>
<li style="background:{Y}">{svg('orange')}<h3 class="bl-d">Leave TikTok</h3><p>Turn the best three slideshows into Instagram carousel ads for women 21 to 30 who follow wellness and recipes.</p></li>
<li style="background:{G};color:{C}">{svg('rasp')}<h3 class="bl-d">Send them to the shelf</h3><p>Show people who engaged a “Find Bloom Pop at Walmart” ad.</p></li></ul></div></section>
<section class="bl-goal"><div class="bl-w"><div class="bl-hd"><h2 class="bl-d">What I’d track</h2><p>Targets I set before any data. None of these are results.</p></div><dl>{''.join(f'<div><dt>{a}</dt><dd class="bl-d">{b}</dd></div>' for a,b in goals)}</dl>
<p class="bl-note">Independent, uncommissioned concept. Not affiliated with Bloom Nutrition. Drinks and fruit are my own illustrations. Creator data: Modash.</p></div></section>
<a class="ld-next ld-next--fn" href="../fieldnote/"><span>Next</span><b>Fieldnote.</b></a>
</main>'''
js = '''<script>
(function(){var calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
[].forEach.call(document.querySelectorAll('.bl-ph'),function(b,n){var s=b.querySelectorAll('.bl-sl'),d=b.querySelectorAll('.bl-ph__n span'),i=0,t=0,on=false;
function go(k){i=(k+s.length)%s.length;[].forEach.call(s,function(x,j){x.className='bl-sl'+(j===i?' is-on':j<i?' is-past':'');d[j].className=j===i?'on':''})}
function run(){clearInterval(t);if(on&&!calm)t=setInterval(function(){go(i+1)},2900)}
b.addEventListener('click',function(){go(i+1);run()});
new IntersectionObserver(function(e){on=e[0].isIntersecting;setTimeout(run,n*900)},{threshold:.4}).observe(b)})})();
</script>
'''
# replaced Dec 30 by tools/spec/bloom-olipop/build.py; this old version must not overwrite it
if 0: page('bloom-spec','ld-bl','Pour Decisions: a Bloom Pop concept','Pour Decisions: an independent, uncommissioned Dry January campaign concept for Bloom Pop, built for small creators and TikTok slideshows.','og-spec.jpg?v=1',bloom,['fraunces-black','lexend'],js)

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

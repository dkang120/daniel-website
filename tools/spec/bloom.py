"""Builds work/bloom-spec (Pour Decisions). Replaces what sits between the skip link and </main>; the page's head and scripts stay as they are.
Run: python3 tools/spec/bloom.py && python3 tools/bust.py, then python3 tools/spec/deck.py for the PDF.   Styles: css/spec.css, then css/bloom.css."""
import random, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from art import *
R = pathlib.Path(__file__).resolve().parents[2]
top = '<nav class="ld-top" aria-label="Page"><a href="../../#work">← Work</a><a href="../../assets/Daniel-Kang-Resume.pdf?v=17" target="_blank" rel="noopener">résumé ↗</a></nav>'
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
    return f'<figure><button class="bl-ph" type="button" aria-label="{label}: next slide">{s}<span class="bl-ph__n" aria-hidden="true">'+''.join(f'<span{" class=on" if i==0 else ""}></span>' for i in range(5))+f'</span></button><figcaption>{cap}</figcaption></figure>'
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
HOT = 'radial-gradient(90% 70% at 50% 108%,#ff7ac0 0,#ff0088 62%)'
hooks = [(M,'#fff','cherry','Mocktail recipes','dry january mocktails that actually taste good'),(G,'#fff','lemon','Order vs. make','what i’d order vs. what i make now'),(P,G,'rasp','Dry January diary','week 2 of dry january, honest update'),(L,G,'orange','Flavor ranking','ranking every bloom pop flavor so you don’t have to')]
hk = ''.join(f'<li><div style="background:{b};color:{c}"><em>{x}</em>{svg(i)}</div><h3 class="bl-d">{n}</h3></li>' for b,c,i,n,x in hooks)
who = [(P,'Campus life','5K to 20K followers'),(Y,'Day in the life, 9-to-5','10K to 50K followers'),(MINT,'Recipes and mocktails','5K to 50K followers')]
ads = [(f'<div class="bl-ad" style="background:{HOT};color:#fff"><em>dry january mocktails for college girls on a budget</em>{pic("dirty")}</div>','60%','TikTok Spark Ads','Top 10% of posts by save rate, after 72 hours'),
       (f'<div class="bl-ad bl-ad--sq" style="background:{Y}"><b class="bl-d">Creamsicle</b>{pic("cream")}</div><div class="bl-ad bl-ad--nx" style="background:{MINT}"></div>','25%','Instagram carousels','Women 21 to 30 into wellness and recipes'),
       (f'<div class="bl-ad" style="background:{G};color:{C}"><b class="bl-d">Find Bloom Pop at Walmart</b>{pic("fizz")}</div>','15%','Store-locator ads','Everyone who engaged')]
ah = ''.join(f'<li><div class="bl-ads__f">{a}</div><div><h3 class="bl-d">{n}</h3><strong>{h}</strong><p>{t}</p></div></li>' for a,n,h,t in ads)
tg = [('600','slideshows'),('10M','organic views'),('+25%','save rate, week 1 to week 4'),('90%','of creator posts go live')]
bloom = SYMS+f"""
<main id="main">
<header class="bl-hero">{top}{bub}
{fr('orange','5vw','12svh','min(15vw,190px)',-8)}{fr('cherry','17vw','62svh','min(17vw,210px)',-6)}{fr('lime','-3vw','50svh','min(12vw,150px)')}{fr('rasp','75vw','58svh','min(14vw,170px)',10)}{fr('lemon','92vw','44svh','min(13vw,160px)')}{fr('mint','63vw','8svh','min(8vw,100px)',18)}
<h1 class="bl-d"><span>Pour</span><span>Decisions.</span></h1>
{pic('dirty','bl-hero__drink')}
<p class="bl-burst bl-d">{sun}<span>Dry<br>January</span></p>
<p class="bl-hero__sub">Bloom Pop<br>January 4 to 31, 2027</p>
</header>
<section class="bl-fz"><h2 class="bl-d">Dry January, <span>but make it fizzy.</span></h2><div>{''.join(pic(m[0]).replace('stroke="#d8f20f"','stroke="#ff0088"') for m in menu)}</div></section>
<section class="bl-menu"><div class="bl-w"><div class="bl-hd"><h2 class="bl-d">The menu</h2></div><ul>{mh}</ul></div></section>
<section class="bl-play"><div class="bl-w"><h2 class="bl-d">Slideshows</h2>{ph1}{ph2}</div></section>
<section class="bl-hk"><div class="bl-w"><div class="bl-hd"><h2 class="bl-d">Four hooks</h2></div><ul>{hk}</ul></div></section>
<section class="bl-who"><div class="bl-w"><h2 class="bl-d"><b>50</b> creators</h2><ul>{''.join(f'<li style="background:{b}"><h3 class="bl-d">{n}</h3><p>{t}</p></li>' for b,n,t in who)}</ul></div></section>
<section class="bl-cal"><div class="bl-w"><div class="bl-hd"><h2 class="bl-d">Four weeks in January</h2></div>
<ol class="bl-wk" aria-hidden="true"><li>Mon</li><li>Tue</li><li>Wed</li><li>Thu</li><li>Fri</li><li>Sat</li><li>Sun</li></ol><ol aria-label="January 4 to 31, 2027">{days}</ol>
<ul class="bl-key"><li><i style="background:{Y}"></i>Brief</li><li><i style="background:{P}"></i>Post</li><li><i style="background:{M}"></i>Recap</li></ul></div></section>
<section class="bl-ads"><div class="bl-w"><div class="bl-hd"><h2 class="bl-d">Paid</h2></div><ul>{ah}</ul></div></section>
<section class="bl-tg"><div class="bl-w"><h2 class="bl-d">Targets</h2><dl>{''.join(f'<div><dt>{t}</dt><dd class="bl-d">{n}</dd></div>' for n,t in tg)}</dl></div></section>
</main>"""
p = R/'work/bloom-spec/index.html'; s = p.read_text()
k = 'Skip to main content</a>\n'; a = s.index(k)+len(k); b = s.index('</main>')+7
s = s[:a]+bloom+s[b:]
if 'css/bloom.css' not in s: s = s.replace('</script>\n<script>addEventListener("pagereveal"', '</script>\n<link rel="stylesheet" href="../../css/bloom.css?v=0">\n<script>addEventListener("pagereveal"', 1)
assert 'css/bloom.css' in s
p.write_text(s); print('built')

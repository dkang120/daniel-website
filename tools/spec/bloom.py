"""Pour Decisions (Bloom Pop). One set of sections, two outputs:
  python3 tools/spec/bloom.py        -> work/bloom-spec/index.html (what sits between the skip link and </main>; head stays as it is)
  python3 tools/spec/deck.py         -> assets/Bloom-Spec-Daniel-Kang.pdf, the same sections as 16:9 slides
Then python3 tools/bust.py. Styles: css/bloom.css (fonts, hero and colors come from css/spec.css)."""
import random, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from art import *
R = pathlib.Path(__file__).resolve().parents[2]
dr = D()
HOT = 'radial-gradient(90% 70% at 50% 108%,#ff7ac0 0,#ff0088 62%)'
_u = [0]
def pic(k, cls=''):   # own ids per copy: a hidden copy would otherwise blank the others
    _u[0] += 1; n = _u[0]
    return f'<svg class="{cls}" viewBox="0 0 240 320" aria-hidden="true">'+re.sub(r'(id="|url\(#)(d\d+g?)', rf'\g<1>\2-{n}', dr[k])+'</svg>'
def pink(s): return s.replace(f'stroke="{Y}"', f'stroke="{M}"')   # the lime straw disappears on lime
def fr(k, x, y, w, r=0): return f'<span class="fr" style="left:{x};top:{y};width:{w};rotate:{r}deg">{svg(k)}</span>'
random.seed(6)
bub = ''.join(f'<i class="bub{" bub--f" if i%3==0 else ""}" style="left:{(random.uniform(24,76) if i%2 else random.choice([random.uniform(2,20),random.uniform(80,97)])):.1f}%;width:{(z:=random.choice([8,12,18,28,40]))}px;height:{z}px;animation-duration:{random.uniform(8,17):.1f}s;animation-delay:-{random.uniform(0,16):.1f}s"></i>' for i in range(22))
sun = f'<svg viewBox="0 0 200 200" aria-hidden="true">{star(100,100,100,76,16,Y)}</svg>'
top = '<nav class="ld-top" aria-label="Page"><a href="../../#work">← Work</a><a href="../../assets/Daniel-Kang-Resume.pdf?v=17" target="_blank" rel="noopener">résumé ↗</a></nav>'

# ---- pieces
def cap(a, b='', c=''): return f'<p class="cap"><b>{a}</b>'+(f'<i>{b}</i>' if b else '')+(f'<span>{c}</span>' if c else '')+'</p>'
def sec(cls, label, body, side=''): return f'<section class="q {cls}"><div class="q-w"><div class="q-h"><h2>{label}</h2>'+(f'<p>{side}</p>' if side else '')+f'</div>{body}</div></section>'
def say(bg, fg, t): return f'<li class="t" style="background:{bg};color:{fg}"><em>{t}</em></li>'
def mix(bg, fg, k, n, t): return f'<li class="t t--m" style="background:{bg};color:{fg}"><h3 class="bl-d">{n}</h3>{pink(pic(k)) if bg==Y else pic(k)}<p>{t}</p></li>'

hero = f'''<header class="bl-hero">@TOP@{bub}
{fr('orange','5vw','12svh','min(15vw,190px)',-8)}{fr('cherry','17vw','62svh','min(17vw,210px)',-6)}{fr('lime','-3vw','50svh','min(12vw,150px)')}{fr('rasp','75vw','58svh','min(14vw,170px)',10)}{fr('lemon','92vw','44svh','min(13vw,160px)')}{fr('mint','63vw','8svh','min(8vw,100px)',18)}
<h1 class="bl-d"><span>Pour</span><span>Decisions.</span></h1>
{pic('dirty','bl-hero__drink')}
<p class="bl-burst bl-d">{sun}<span>Dry<br>January</span></p>
</header>'''
order = ['dirty','fizz','cream','office','spritz','mule']
intro = f'''<section class="q q-in"><div class="q-w"><div class="q-t"><h2>Pour Decisions</h2><p>Dry January for Bloom Pop</p></div>
<dl class="q-m"><div><dt>Scope</dt><dd>Creators, organic, paid</dd></div><div><dt>Channels</dt><dd>TikTok, Instagram</dd></div><div><dt>Retail</dt><dd>Walmart</dd></div><div><dt>Dates</dt><dd>January 4 to 31, 2027</dd></div></dl>
<div class="dq"><div class="t bz" style="background:{Y};color:{G}"><h3 class="bl-d">Dry January, <span>but make it fizzy.</span></h3><div>{''.join(pink(pic(k)) for k in order)}</div></div><div class="t bc" style="background:{P}">{svg('cherry')}</div></div></div></section>'''
s1 = sec('q-5','Students','<ul class="row">'+say(M,'#fff','dry january mocktails for college girls on a budget')+mix(P,G,'dirty','Dirty Shirley','Bloom Pop Shirley Temple, lime, 3 cherries, pebble ice')+mix(MINT,G,'fizz','Raspberry Fizz','Bloom Pop Raspberry Lemon, frozen raspberries, mint')+mix(Y,G,'cream','Creamsicle','Bloom Pop Orange, a splash of vanilla oat milk')+say(G,'#fff','save this for girls’ night. Bloom Pop is at Walmart')+'</ul>'+cap('TikTok slideshow','18 to 24'))
s2 = sec('q-5','The 9-to-5','<ul class="row">'+say(G,'#fff','5 mocktails i make instead of a $16 after-work drink')+mix(MINT,G,'office','Office Shirley','Bloom Pop Shirley Temple over ice, lemon twist, in a coupe')+mix(M,'#fff','spritz','Spritz-ish','Bloom Pop Orange, soda water, orange wheel')+mix(P,G,'mule','Berry Mule','Bloom Pop Raspberry Lemon, fresh ginger, lime')+say(Y,G,'which one are you making friday? tell me below')+'</ul>'+cap('TikTok slideshow','22 to 30'))
hooks = [(M,'#fff','cherry','Mocktail recipes','dry january mocktails that actually taste good'),(G,'#fff','lemon','Order vs. make','what i’d order vs. what i make now'),(P,G,'rasp','Dry January diary','week 2 of dry january, honest update'),(L,G,'orange','Flavor ranking','ranking every bloom pop flavor so you don’t have to')]
hk = sec('q-4','Hooks','<ul class="row">'+''.join(f'<li><div class="t" style="background:{b};color:{c}"><em>{x}</em>{svg(i)}</div>{cap(n)}</li>' for b,c,i,n,x in hooks)+'</ul>')
menu = [('dirty',M,'Dirty Shirley','Shirley Temple'),('fizz',MINT,'Raspberry Fizz','Raspberry Lemon'),('cream',Y,'Creamsicle','Orange'),('office',P,'Office Shirley','Shirley Temple'),('spritz','#ff5cae','Spritz-ish','Orange'),('mule',L,'Berry Mule','Raspberry Lemon')]
mn = sec('q-6','Menu','<ul class="gr">'+''.join(f'<li><div class="t" style="background:{c}">{pic(k)}</div>{cap(n,f)}</li>' for k,c,n,f in menu)+'</ul>')
who = [('Campus life','5K to 20K followers',P,'cherry'),('Day in the life, 9-to-5','10K to 50K followers',Y,'lemon'),('Recipes and mocktails','5K to 50K followers',MINT,'rasp')]
brief = [('Make','3 slideshows a week'),('Include','Bloom Pop by slide 2, the flavor name, “at Walmart,” the paid-partnership label'),('Leave out','Alcohol, other sodas, health claims beyond the can'),('Pay','Flat fee per post, plus a bonus for the most saves')]
cr = sec('q-3','50 creators','<ul class="gr">'+''.join(f'<li><div class="t" style="background:{b}">{svg(i)}</div>{cap(n,f)}</li>' for n,f,b,i in who)+'</ul><dl class="q-m q-b">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in brief)+'</dl>')
fruit = ['cherry','rasp','orange','lemon']; days = ''
for d in range(4,32):
    w=(d-4)//7; k=(d-4)%7
    c,n = [('b','Brief'),('p','Post'),('p','Post'),('p','Post'),('r','Recap'),('',''),('','')][k]
    days += f'<li class="dy{" dy--"+c if c else ""}">{d}'+(f'<small>{n}</small>' if n else '')+(svg(fruit[w]) if c=='p' else '')+'</li>'
cal = sec('q-cal','January','<ol class="wk" aria-hidden="true">'+''.join(f'<li>{x}</li>' for x in 'Mon Tue Wed Thu Fri Sat Sun'.split())+f'</ol><ol class="days" aria-label="January 4 to 31, 2027">{days}</ol><ul class="key"><li><i style="background:{Y}"></i>Brief</li><li><i style="background:{P}"></i>Post</li><li><i style="background:{M}"></i>Recap</li></ul>')
pd = sec('q-ads','Paid',f'''<ul class="row"><li><div class="t" style="background:{HOT};color:#fff"><em>dry january mocktails for college girls on a budget</em>{pic('dirty')}</div>{cap('TikTok Spark Ads','60%','Top 10% of posts by save rate, after 72 hours')}</li>
<li class="ig"><div><div class="t" style="background:{Y};color:{G}"><h3 class="bl-d">Creamsicle</h3>{pic('cream')}</div><div class="t" style="background:{MINT};color:{G}"><h3 class="bl-d">Raspberry Fizz</h3>{pic('fizz')}</div></div>{cap('Instagram carousels','25%','Women 21 to 30 into wellness and recipes')}</li>
<li><div class="t" style="background:{G};color:{C}"><h3 class="bl-d">Find<br>Bloom Pop<br>at Walmart</h3>{pic('mule')}</div>{cap('Store-locator ads','15%','Everyone who engaged')}</li></ul>''')
tg = sec('q-tg','Targets','<dl>'+''.join(f'<div><dd>{n}</dd><dt>{t}</dt></div>' for n,t in [('600','Slideshows'),('10M','Organic views'),('+25%','Save rate, week 1 to week 4'),('90%','Of creator posts go live')])+'</dl>')
SLIDES = [hero.replace('@TOP@',''), intro, s1, s2, hk, mn, cr, cal, pd, tg]
END = f'''<header class="bl-hero bl-end">{fr('cherry','60px','30px','190px',-8)}{fr('orange','1190px','60px','200px',8)}{fr('lime','1210px','520px','190px')}{fr('rasp','90px','500px','190px',-10)}<div><h2 class="bl-d">Save this for<br>girls’ night.</h2><a href="https://hidanielkang.com">hidanielkang.com</a></div></header>'''   # last slide, PDF only

if __name__ == '__main__':
    p = R/'work/bloom-spec/index.html'; s = p.read_text()
    k = 'Skip to main content</a>\n'; a = s.index(k)+len(k); b = s.index('</main>')+7
    s = s[:a]+SYMS+'\n<main id="main">\n'+'\n'.join([hero.replace('@TOP@',top)]+SLIDES[1:])+'\n</main>'+s[b:]
    s = re.sub(r"<script>\n\(function\(\)\{var calm=.*?</script>\n", '', s, flags=re.S)
    if 'css/bloom.css' not in s: s = s.replace('<script>addEventListener("pagereveal"', '<link rel="stylesheet" href="../../css/bloom.css?v=0">\n<script>addEventListener("pagereveal"', 1)
    assert 'css/bloom.css' in s
    p.write_text(s); print('built')

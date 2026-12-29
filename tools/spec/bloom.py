"""Pour Decisions (Bloom Pop). One set of sections, two outputs. Order to run:
  python3 tools/spec/bloom_art.py    -> images/bloom/*.webp, the finished pieces (key visual, TikToks, ads, endcap)
  python3 tools/spec/bloom.py        -> work/bloom-spec/index.html (what sits between the skip link and </main>; the head stays as it is)
  python3 tools/bust.py
  python3 tools/spec/deck.py         -> assets/Bloom-Spec-Daniel-Kang.pdf, the same sections as 16:9 slides
Styles: css/bloom.css."""
import hashlib, pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
v = lambda f: hashlib.md5((R/f).read_bytes()).hexdigest()[:8]
def img(n, alt, w, h, cls='', lazy=True):
    f = f'images/bloom/{n}.webp'; return f'<img class="{cls}" src="../../{f}?v={v(f)}" alt="{alt}" width="{w}" height="{h}"'+(' loading="lazy"' if lazy else '')+' decoding="async">'
top = '<nav class="ld-top" aria-label="Page"><a href="../../#work">← Work</a><a href="../../assets/Daniel-Kang-Resume.pdf?v=17" target="_blank" rel="noopener">résumé ↗</a></nav>'
def head(t, *facts): return f'<div class="hd"><h2>{t}</h2><p>'+''.join(f'<span>{f}</span>' for f in facts)+'</p></div>'
def full(n, alt, cls=''): return f'<section class="fl {cls}">{img(n,alt,2400,1350)}</section>'
def tk(p, alts): return '<ol class="tt">'+''.join(f'<li>{img(f"{p}-{i}",a,720,1280)}</li>' for i,a in enumerate(alts,1))+'</ol>'

hero = f'''<header class="kv">@TOP@<h1 class="vh">Pour Decisions: Dry January for Bloom Pop</h1>{img('kv','Key visual: a cold can of Bloom Pop Shirley Temple on a pink set. Pour Decisions. Dry January, but make it fizzy.',2400,1350,'w',False)}{img('kv-tall','Key visual, vertical: a cold can of Bloom Pop Shirley Temple. Pour Decisions.',1080,1920,'n',False)}</header>'''
s1 = '<section class="s">'+head('Girls’ night','TikTok slideshow','Students, 18 to 24')+tk('st',['Slide 1: dry january mocktails for college girls on a budget','Slide 2: Dirty Shirley recipe','Slide 3: Raspberry Fizz recipe','Slide 4: Creamsicle recipe','Slide 5: save this for girls’ night, bloom pop is at walmart'])+'</section>'
s2 = '<section class="s s--g">'+head('After work','TikTok slideshow','Young professionals, 22 to 30')+tk('ni',['Slide 1: 3 mocktails i make instead of a $16 after-work drink','Slide 2: Office Shirley recipe','Slide 3: Spritz-ish recipe','Slide 4: Berry Mule recipe','Slide 5: which one are you making friday? tell me below'])+'</section>'
ig = '<section class="s s--ig">'+head('The carousel','Instagram','Women 21 to 30')+'<ol class="ig">'+''.join(f'<li>{img(f"ig-{i}",a,1080,1350)}</li>' for i,a in enumerate(['Frame 1: New year, same you.','Frame 2: Better drink order.','Frame 3: 3 to 4g sugar. Zero proof.'],1))+'</ol></section>'
ads = [('spark','TikTok Spark Ad for the Dirty Shirley slide',720,1280,'60%','TikTok Spark Ads','Top 10% of posts by save rate, boosted after 72 hours'),('ig-1','Instagram carousel ad, first frame',1080,1350,'25%','Instagram carousels','The best three slideshows, for women 21 to 30 into wellness and recipes'),('story','Instagram Story ad: Skip the $16 drink. Shop at Walmart.',720,1280,'15%','Store-locator ads','Everyone who engaged, sent to Walmart')]
pd = '<section class="s s--p">'+head('Paid','Share of budget')+'<ul class="pd">'+''.join(f'<li><div>{img(n,a,w,h)}</div><p><b>{x}</b><strong>{t}</strong><span>{d}</span></p></li>' for n,a,w,h,x,t,d in ads)+'</ul></section>'
wm = full('walmart','A Walmart endcap stocked with Bloom Pop. Header: Pour Decisions start here.')
wk = [('st','Shirley Temple','January 4','Mocktail recipes','dry january mocktails that actually taste good'),('rl','Raspberry Lemonade','January 11','Order vs. make','what i’d order vs. what i make now'),('co','Classic Orange','January 18','Dry January diary','week 3 of dry january, honest update'),('wl','All five','January 25','Flavor ranking','ranking every bloom pop flavor so you don’t have to')]
cal = '<section class="s s--w">'+head('Four weeks','600 slideshows','January 4 to 31, 2027')+'<ol class="wk">'+''.join(f'<li class="k-{k}"><div><i>{d}</i><h3>{h}</h3><p>“{q}”</p></div><img src="../../images/bloom/can-{k}.webp?v={v(f"images/bloom/can-{k}.webp")}" alt="Bloom Pop {f}" width="697" height="1354" loading="lazy"></li>' for k,f,d,h,q in wk)+'</ol><ul class="rh"><li><b>Monday</b>Brief goes out</li><li><b>Tuesday to Thursday</b>50 creators post</li><li><b>Friday</b>Recap, then the best posts get boosted</li></ul></section>'
who = [('Campus life','5K to 20K followers'),('Day in the life, 9-to-5','10K to 50K followers'),('Recipes and mocktails','5K to 50K followers')]
brief = [('Make','3 slideshows a week'),('Include','Bloom Pop by slide 2, the flavor name, “at Walmart,” the paid-partnership label'),('Leave out','Alcohol, other sodas, health claims beyond the can'),('Pay','Flat fee per post, plus a bonus for the most saves')]
cr = '<section class="s s--c"><div class="cr"><div><h2><b>50</b>creators</h2><ul>'+''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a,b in who)+'</ul></div><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in brief)+'</dl></div></section>'
tg = '<section class="s s--t">'+head('Targets')+'<dl class="tg">'+''.join(f'<div><dd>{n}</dd><dt>{t}</dt></div>' for n,t in [('10M','organic views'),('+25%','save rate, week 1 to week 4'),('600','slideshows'),('90%','of creator posts go live')])+'</dl></section>'
end = full('lineup','Five cans of Bloom Pop in a row on green. Same time Friday?','end')
SECTIONS = [hero, s1, s2, ig, pd, wm, cal, cr, tg, end]

if __name__ == '__main__':
    p = R/'work/bloom-spec/index.html'; s = p.read_text()
    k = 'Skip to main content</a>\n'; a = s.index(k)+len(k); b = s.index('</main>')+7
    s = s[:a]+'<main id="main" class="bp">\n'+'\n'.join(SECTIONS).replace('@TOP@',top)+'\n</main>'+s[b:]
    assert 'css/bloom.css' in s
    p.write_text(s); print('built')

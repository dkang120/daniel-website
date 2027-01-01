"""Builds Home, Work, About, Essays, Beyond, 404 and the six case pages from one place. Run: python3 tools/open/build.py
Needs only css/open.css and js/open.js. [solidcore], Fieldnote and Bloom are independent pages; only the résumé link on the first two is kept in step (last lines)."""
import hashlib, json, pathlib, re, subprocess
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent.parent
HERE = pathlib.Path(__file__).resolve().parent
ES = json.loads((HERE / "essays.json").read_text())
LINE = json.loads((HERE / "jc-views-line.json").read_text())
ANALYTICS = (HERE / "analytics.html").read_text()
v = lambda p: hashlib.md5((R / p).read_bytes()).hexdigest()[:8]
CV = "assets/Daniel-Kang-Resume.pdf?v=23"
MAIL = "kangd4u@gmail.com"   # shown as the label; a click copies it (js/open.js)
MEGA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 6a13 13 0 0 0 8.4-2.8A1 1 0 0 1 21 4v12a1 1 0 0 1-1.6.8A13 13 0 0 0 11 14H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"/><path d="M6 14a12 12 0 0 0 2.4 7.2 2 2 0 0 0 3.2-2.4A8 8 0 0 1 10 14"/><path d="M8 6v8"/></svg>'

def dim(p):
    return Image.open(R / p).size

def img(p, alt, eager=False, r=None, extra=""):
    w, h = dim(p)
    return f'<img src="{{}}{p}?v={v(p)}" alt="{alt}" width="{w}" height="{h}" {"fetchpriority=high" if eager else "loading=lazy decoding=async"}{extra}>'

def ratio(p):
    w, h = dim(p); return round(w / h, 4)

def cell(p, alt, cap="", r=None, tag="figure", eager=False, body=""):
    c = f'<figcaption class="s">{cap}</figcaption>' if cap else ""
    return f'<{tag} style="--r:{r or ratio(p)}">{img(p, alt, eager)}{c}{body}</{tag}>'

def row(*cells, cls="row--s sw", tag="div", label=""):
    t = f' tabindex="0" role="group" aria-label="{label}"' if label else ""
    if tag == "ul" and label: t = f' tabindex="0" aria-label="{label}"'
    return f'<{tag} class="row {cls}"{t}>{"".join(cells)}</{tag}>'

def page(path, title, desc, main, og="images/og-v7.jpg", here="", foot=True, head="", first=""):
    up = "../" * (path.count("/")) if path != "404.html" else "/"
    url = "https://hidanielkang.com/" + path.replace("index.html", "")
    nav = [("work", up + "work/"), ("recommendations", up + "recommendations/"), ("about", up + "about/"), ("essays", up + "writing/"), ("beyond", up + "beyond/")]
    li = "".join(f'<li><a href="{h}"{" aria-current=page" if n == here else ""}>{n}</a></li>' for n, h in nav)
    home = up or "./"
    # ways to reach Daniel first, then the pages in the header's order
    f = f'''<footer class="ft"><p>© 2026 daniel kang</p><ul><li><button type="button" data-mail aria-label="Copy email address {MAIL}">{MAIL}</button></li><li><a href="{up}{CV}" target="_blank" rel="noopener">résumé</a></li><li><a href="https://www.linkedin.com/in/danielkanggg" target="_blank" rel="noopener">linkedin</a></li></ul><ul><li><a href="{up}about/">about</a></li><li><a href="{up}writing/">essays</a></li><li><a href="{up}beyond/">beyond</a></li></ul></footer>'''
    robots = '<meta name="robots" content="noindex">' if path == "404.html" else f'<link rel="canonical" href="{url}">'
    s = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:site_name" content="Daniel Kang">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://hidanielkang.com/{og}?v={v(og)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://hidanielkang.com/{og}?v={v(og)}">
<meta name="theme-color" content="#fcfcfb">
<link rel="icon" href="{up}images/mega-icon.svg?v=1" type="image/svg+xml"><link rel="icon" href="{up}images/mega-icon-64.png?v=1" type="image/png" sizes="64x64"><link rel="apple-touch-icon" href="{up}images/mega-touch-180.png?v=1">
<link rel="preload" href="{up}fonts/heros-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}css/open.css?v={v("css/open.css")}">
{head}{ANALYTICS}
<script src="{up}js/open.js?v={v("js/open.js")}" defer></script>
</head>
<body>
{first}<a class="skip" href="#main">Skip to content</a>
<header class="hd"><p class="hd__n"><a class="hd__l" href="{home}" aria-label="Daniel Kang, home">{MEGA}<span>daniel kang</span></a><span class="hd__r">Growth Marketing Intern at Mai Pilates</span></p><nav aria-label="Primary"><details class="mn"><summary aria-label="Menu"><i></i></summary><div class="mn__d"><ul>{li}<li><a href="{up}{CV}" target="_blank" rel="noopener">résumé</a></li></ul><ul class="mn__c"><li><a href="https://www.linkedin.com/in/danielkanggg" target="_blank" rel="noopener">linkedin</a></li><li><button type="button" data-mail aria-label="Copy email address {MAIL}">{MAIL}</button></li><li>San Ramon, CA</li></ul></div></details></nav></header>
{main.replace("{}", up)}
{f if foot else ""}
</body>
</html>
'''
    out = R / path; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(s)

# ---------- travel photos, on About
photos = [("images/hero-2-2000.webp", "Daniel and a friend at Byodo-in temple in Uji, Japan", "Uji, Japan", "58% 50%"),
          ("images/hero-1-2000.webp", "Daniel and a friend with the deer in Nara, Japan", "Nara, Japan", "30% 50%"),
          ("images/life-ramallah.webp", "Two people talking in the shade of a workshop on a Ramallah side street", "Ramallah, Palestine", "50% 60%"),
          ("images/hero-6-2000.webp", "A Seoul street reflected in a convex mirror", "Seoul, South Korea", "50% 50%")]
# travel photos: a row on desktop, a swipe on phones. They sit on About since Dec 31 2026 (Home got shorter).
swipe = row(*[cell(p, a, c, r=0.75).replace("<img ", f'<img style="object-position:{o}" ', 1) for p, a, c, o in photos], label="Travel photos", cls="sw")

# ---------- home: one line in the middle, pictures of work and life circling it
JS = '<script>document.documentElement.classList.add("js")</script>\n'   # the quiet filter waits for the script that lifts it
# A moving picture: the first name shows, js/open.js cuts through the rest under the pointer. Names are files in images/ without .webp; CLIP is Mai Pilates's clip.
def frame(pics, eager=True):
    f = lambda n: f'{{}}images/{n}.webp?v={v(f"images/{n}.webp")}'
    if pics == "CLIP":
        c = "media/tile-mai-studio.mp4"
        return f'<span class="fr"><video class="on" src="{{}}{c}?v={v(c)}" poster="{f("st-mai")}" muted loop playsinline preload="none" aria-hidden="true"></video></span>'
    if pics.startswith("NUM"):   # a number drawn as a picture: NUM color|small line|number, then any pictures
        col, small, big, *k = pics[4:].split("|")
        return f'<span class="fr"{more(k, f)}><span class="nu on" style="background:{col}">{small}<b style="--c:{min(52, 200 // len(big))}cqw">{big}</b></span></span>'
    k = pics.split()
    return f'<span class="fr"{more(k[1:], f)}><img class="on" src="{f(k[0])}" alt="" decoding="async"{"" if eager else " loading=lazy"}></span>'
more = lambda k, f: f' data-more="{" ".join(map(f, k))}"' if k else ""
def still(pics, r, name, line, href, go):
    t = f'a href="{{}}{href}"' if href else "span"
    return f'<{t} class="st" style="--r:{r}">{frame(pics)}<span class="cap"><b>{name}</b><i>{line}</i>{f"""<span class="go">{go}</span>""" if go else ""}</span></{t.split()[0]}>'
# pictures, width to height, name, line, link, word for the link, in the order they circle. The first one starts at the bottom, in the middle.
RING = [
    ("st-ram1", .75, "Ramallah, Palestine", "Volunteering with kids and families", "beyond/", ""),
    ("sq-sc2 sq-sc3 sq-sc1", 1, "[solidcore]", "Campaign concept", "work/solidcore/", "see it"),
    ("st-tm1 st-tm2 st-tm3", 1.5, "TMU Business Network", "0 to 1,000+ members in nine months", "work/tmu-business-network/", "case study"),
    ("st-uji1", .75, "Uji, Japan", "Byodo-in, the temple on the 10 yen coin", "about/#travel", ""),
    ("st-bl1 st-bl2 st-bl3", .8, "Bloom Nutrition", "Campaign concept", "work/bloom-spec/", "see it"),
    ("st-f191", 1.52, "Fitness 19", "#1 in the club, 35 memberships in December", "work/fitness-19/", "case study"),
    ("st-nara1", .75, "Nara, Japan", "The famous deer", "about/#travel", ""),
    ("CLIP", 1, "Mai Pilates", "Growth marketing intern, in progress", "", ""),
    ("st-sw1", 1.5, "Still Water Camps", "Pitch deck for a $20K ask", "", ""),
    ("st-jc1 st-jc2 st-jc3", .8, "JC in Me", "155K+ organic views in 90 days", "work/jc-in-me/", "case study"),
]
RES = [("155K+", "organic views", "work/jc-in-me/"), ("#1", "in club membership sales", "work/fitness-19/"), ("0 to 1,000+", "members", "work/tmu-business-network/")]
home = f'''<main class="hm" id="main" tabindex="-1">
<div class="mid"><h1><span class="vh">Daniel Kang, </span><span class="l">social media </span><span class="l">marketer </span><span class="l">who can sell.</span></h1>
<ul class="res">{"".join(f'<li><a href="{{}}{u}"><b>{a}</b> {b}</a></li>' for a, b, u in RES)}</ul>
<ul class="go2"><li><a href="{{}}work/">work</a></li><li><a href="{{}}recommendations/">recommendations</a></li><li><a href="{{}}about/">about</a></li><li><a href="{{}}writing/">essays</a></li><li><a href="{{}}beyond/">beyond</a></li><li><a href="{{}}{CV}" target="_blank" rel="noopener">résumé</a></li></ul></div>
<div class="ring" role="group" aria-label="Work and life">{"".join(still(*x) for x in RING)}</div>
<p class="foot"><span>Bay Area</span><span>open to social media marketing roles</span></p>
</main>'''
page("index.html", "Daniel Kang, social media marketer", "Daniel Kang: 155K+ organic views in 90 days, a LinkedIn group from 0 to 1,000+ members in 9 months, 35 gym memberships sold in December. Social media marketing and sales in San Ramon, CA.", home, foot=False,
     # until Jan 1 2027 the work sat on Home: old links to a project or to the billboard still find it
     head='<script>if(/^#(work$|contact$|p-)/.test(location.hash))location.replace("work/"+location.search+location.hash)</script>\n' + JS + (HERE / "person.html").read_text())

# ---------- work: everything, twelve squares. Pictures come from tools/open/squares.py.
GRID = [
    ("p-jc", "sq-jc1 sq-jc2 sq-jc3", "JC in Me", "155K+ organic views in 90 days", "work/jc-in-me/", "case study"),
    ("p-fitness19", "NUM #c8102e|sold in December|35|sq-f191", "Fitness 19", "#1 in club membership sales", "work/fitness-19/", "case study"),
    ("p-tmu", "sq-tm1 sq-tm2 sq-tm3", "TMU Business Network", "0 to 1,000+ LinkedIn group members", "work/tmu-business-network/", "case study"),
    ("p-solidcore", "sq-sc2 sq-sc3 sq-sc1", "[solidcore]", "Campaign concept", "work/solidcore/", "see it"),
    ("p-bloom", "sq-bl1 sq-bl2 sq-bl3", "Bloom Nutrition", "Campaign concept", "work/bloom-spec/", "see it"),
    ("p-paid", "sq-ml1 sq-ml2 sq-ml3", "ModelLab", "Five Meta ads, $23 test", "work/paid-social/", "case study"),
    ("p-fieldnote", "sq-fn1 sq-fn2 sq-fn3", "Fieldnote", "Brand concept", "work/fieldnote/", "see it"),
    ("p-maimai", "CLIP", "Mai Pilates", "Growth strategy, in progress", "", ""),
    ("p-video", "NUM #141414|top videos by views that were also top by comment rate|0 of 20", "AI Video Research", "What makes people comment", "work/video-research/", "case study"),
    ("p-email", "sq-em1 sq-em2", "ModelLab email", "13-week email series in Klaviyo", "work/email/", "case study"),
    ("p-stillwater", "sq-sw1", "Still Water Camps", "Pitch deck for a $20K ask", "", ""),
]
def tile(i, id, pics, name, line, href, go):
    t = f'a href="{{}}{href}"' if href else "div"
    return f'<li id="{id}"><{t} class="tl">{frame(pics, i < 8)}<span class="cap"><b>{name}</b><i>{line}</i>{f"""<span class="go">{go}</span>""" if go else ""}</span></{t.split()[0]}></li>'
page("work/index.html", "Work — Daniel Kang", "Work by Daniel Kang: an Instagram at 155K+ organic views in 90 days, #1 in club membership sales, a LinkedIn group from 0 to 1,000+ members, Meta ads, and campaign concepts for [solidcore] and Bloom Nutrition.", f'''<main class="wp" id="main" tabindex="-1"><h1 class="vh">Work</h1>
<ul class="gd">{"".join(tile(i, *x) for i, x in enumerate(GRID))}
<li class="bb" id="contact"><button class="bb__b" type="button" data-mail aria-label="Hiring? Say hi. Copy Daniel’s email"><span class="bb__in">{img("images/board-day.webp", "")}<span class="bb__f"><span class="bb__h"><span>hiring?</span><br>say hi.</span></span></span></button><p class="cap" aria-hidden="true"><b>Hiring?</b><i>Copies my email</i></p><p class="vh" id="bb-say" role="status"></p></li></ul>
</main>''', here="work", head=JS)

# ---------- cases
def case(slug, name, lead, meta, body, nxt, desc, og, title=None):
    n_name, n_href = nxt
    m = "".join(f"<span>{x}</span>" for x in meta)
    page(f"work/{slug}/index.html", f"{title or name} — Daniel Kang", desc, f'''<main class="w pg" id="main" tabindex="-1"><p class="pg__k">{name}</p><h1 class="pg__h">{lead}</h1><p class="mt">{m}</p>
{body}
<a class="nx" href="{n_href}"><span class="s">next</span><span class="pg__h">{n_name}</span></a></main>''', og=og, here="work")
sec = lambda h, b, full="": f'<section class="sc"><h2>{h}</h2><div>{b}</div>{f"<div class=full>{full}</div>" if full else ""}</section>'
nums = lambda c, *n: f'<dl class="nb {c}">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in n) + "</dl>"
note = lambda t: f'<p class="s nt">{t}</p>'

pts = " ".join(f"{x},{y}" for x, y in LINE)
chart = f'<div class="bx cv" role="img" aria-label="Instagram Insights over 90 days: 155,718 views, up 401.2 percent, with three spikes"><div class="cv__t"><b>155,718</b><p class="s">views in 90 days</p></div><svg viewBox="0 -4 1000 308" preserveAspectRatio="none" style="height:clamp(140px,22vw,400px);margin-top:clamp(20px,3vw,56px)"><path d="M{pts.replace(" ", "L")}"/></svg></div>'
case("jc-in-me", "JC in Me", "Growing a local gift shop’s Instagram to 155K+ organic views in 90 days.", ["Social Media Manager", "Sep 2025 – Jun 2026", "Strategy, filming, editing, captions, community, reporting"],
 chart + note('Daily views, March to June 2026, traced from the <a class="u" href="{}images/case-jc-insights.webp" target="_blank" rel="noopener">original Instagram Insights screenshot</a>.')
 + nums("", ("+401%", "view growth, from about 31,000 in the 90 days before"), ("69%", "of views from people who didn’t follow the shop"), ("1,020", "followers at the end of the window, up 29%"))
 + f'<figure class="ins"><a href="{{}}images/case-jc-insights.webp" target="_blank" rel="noopener">{img("images/case-jc-insights.webp", "Instagram Insights summary for 90 days: 155,718 views, up 401.2 percent; 1,020 followers, up 29 percent; net followers plus 227")}</a><figcaption class="s">The Insights summary those numbers come from.</figcaption></figure>'
 + sec("Rebuilding the visual identity", "<p>Everything the shop sells comes with a prayer or a message on it. I built one template around that, so a post was recognizable before anyone read the handle.</p>"
   + row(cell("images/case-jc-3.webp", "More than lip balm post: a lip balm beside a lemon", "One bold black headline per post, short enough to read mid-scroll."), cell("images/case-jc-6.webp", "This is what a morning at JC in Me looks like post", "The shop’s own products in soft daylight, with lemons as the recurring prop."), label="Two posts", cls="row--s sw cd") + '<p class="vo" style="margin-top:56px">“a prayer &amp; a message 🍋”</p><p class="s" style="margin-top:10px">Brand voice: lowercase, warm, and one line long.</p>')
 + sec("Building repeatable content series", "<p>I planned three recurring series on a weekly content calendar, each with its own job.</p>",
   row(cell("images/case-jc-2.webp", "Meet Leslie post introducing the owner outside the shop", tag="li", body="<h3>Meet the people</h3><p class=s>The owner and the local makers behind the shelves.</p>"), cell("images/case-jc-7.webp", "What if your hand soap reminded you to pray? post", tag="li", body="<h3>Product stories</h3><p class=s>What each product says, and why someone made it.</p>"), cell("images/case-jc-4.webp", "This is what a gathering at JC in Me looks like post", tag="li", body="<h3>Inside the shop</h3><p class=s>Birthdays, book talks and tea parties, so people could picture coming in.</p>"), tag="ul", label="Three content series") + note("I shot and edited the Reels in CapCut. I drafted captions with Claude and ChatGPT, rewrote them in the shop’s voice, and designed in Canva and Gamma."))
 + sec("Expanding organic discovery", "<p>Once the look was set, I moved to a Reels-led mix to reach people who had never heard of the shop. I replied to comments and DMs, and sent the owner a monthly report on reach, engagement and follower growth.</p><p>My first 30 days brought 18,500+ views. In the 90-day window, the account averaged about 52,000 views every 30 days.</p>"
   + row(*[f'<figure style="--r:.5625"><video src="{{}}media/jc-reel-{n}.mp4?v={v(f"media/jc-reel-{n}.mp4")}" poster="{{}}images/jc-reel-{n}.webp?v={v(f"images/jc-reel-{n}.webp")}" width="576" height="1024" muted loop playsinline preload="none" aria-label="{a}"></video><figcaption class="s">{c}</figcaption></figure>' for n, a, c in [
     ("hope", "Clip from a Reel: hand-labeled bottles on the shop’s lotion bar", "“Let hope rise from the ashes.” 18,199 views, 536 likes and 36 comments. October 2026, made on a return visit."),
     ("prayer", "Clip from a Reel: people gathered outside the shop for prayer night, with a band playing", "Prayer night outside the shop. 16,681 views, 490 likes and 26 comments. October 2026, made on a return visit.")]], label="Clips from two Reels"))
 + '<figure class="qq"><blockquote class="h">“He focuses on what will genuinely connect with people and drive action, not just what looks good visually.”</blockquote><figcaption class="s">Leslie Bess, owner of JC in Me</figcaption></figure>',
 ("Fitness 19", "../fitness-19/"), "JC in Me: a new visual identity, three content series and a Reels-led mix that brought a local gift shop 155K+ organic views in 90 days.", "images/og-jc.jpg")

case("fitness-19", "Fitness 19", "Selling 35 memberships in December, the most in the club.", ["Lead Service Specialist", "Sep 2026 – now", "Dublin, CA"],
 '<div class="bars" role="img" aria-label="35 memberships sold in December"><div class="on" style="--w:100%"><span>sold in December 2026</span><b>35</b></div></div>'
 + nums("nb--2", ("~1 in 4", "new memberships in December were mine, at our district’s top club"), ("#2→#1", "my rank in the club for memberships, November to December"), ("48%", "of my December sign-ups chose a long-term membership over month-to-month, against 27% for the club"), ("#1", "in the club for introductory personal training sales, December"))
 + sec("I ask what stopped them last time", "<p>On a tour I ask two things: what they’re training for, and what got in the way the last time they tried. Then I skip the list of machines and walk them through the gym in terms of that answer.</p><p>By the time we sit down, they’ve told me what they want. If something is still in the way, we work through it at the desk. When coaching fits the goal, I pitch personal training too, backed by my NASM certification.</p>",
   row(cell("images/tile-f19-desk.webp", "The front desk and gym floor at the Fitness 19 club"), cls="row--k"))
 + '<figure class="qq"><blockquote class="h">“Let’s get you set up so you can start this week.”</blockquote><figcaption class="s">How I close, once the tour has covered what they told me. <a class="u" href="../../writing/the-tour-is-the-pitch/">Read the essay</a></figcaption></figure>',
 ("TMU Business Network", "../tmu-business-network/"), "Membership sales at Fitness 19 in Dublin, CA: 35 sold in December, the most at the top club in its district.", "images/og-f19.jpg")

def growth(W, H, cls, fs):
    x = lambda m: round(m / 9 * W); y = lambda n: round(H - n / 1000 * (H - 60))
    p = [(0, 0, "0", "start"), (3, 650, "650+", "after 3 months"), (9, 1000, "1,000+", "after 9 months")]
    a = ["start", "middle", "end"]
    return f'<svg class="{cls}" viewBox="0 0 {W} {H + 36}" aria-hidden="true"><path d="M0 {H}H{W}" stroke="#4a5e88"/>' + "".join(f'<path d="M{x(m)} {y(n)}V{H}" stroke="#4a5e88"/>' for m, n, *_ in p[1:]) + '<path fill="none" stroke="#fff" stroke-width="2.5" d="M' + "L".join(f"{x(m)} {y(n)}" for m, n, *_ in p) + '"/>' + "".join(f'<circle cx="{x(m)}" cy="{y(n)}" r="5" fill="#fff"/><text class="v" x="{x(m)}" y="{y(n) - (18 if n else 30)}" text-anchor="{a[i]}">{t}</text><text x="{x(m)}" y="{H + 28}" text-anchor="{a[i]}">{l}</text>' for i, (m, n, t, l) in enumerate(p)) + "</svg>"
case("tmu-business-network", "TMU Business Network", "Growing a student-professional LinkedIn group from zero to 1,000+ members in nine months.", ["Co-Founder &amp; Director of Marketing", "Sep 2025 – May 2026", "Outreach, partnerships, events, social"],
 row(cell("images/case-tmu-1.webp", "Students and professionals talking at a networking mixer", r=1.78, eager=True), cls="row--k")
 + nums("", ("1,000+", "LinkedIn group members in nine months"), ("10+", "student-professional matches, including people at Deloitte, EY and KPMG"), ("1,300", "members in the group today"))
 + sec("Starting from nothing", "<p>I co-founded it with two other students. We had no members, no events, no following and few industry contacts, so we built each of those ourselves, in partnership with The Master’s University Career Services.</p>")
 + sec("Recruiting students one invite at a time", "<p>Most members joined because one of us asked them directly. I backed those invites with campus fairs, weekly bulletins and social posts.</p>",
   '<div class="bx gr" role="img" aria-label="LinkedIn group members: 0 at the start, 650+ after three months, 1,000+ after nine months"><p>LinkedIn group members</p><p class="s">Reported milestones, not continuous monthly data.</p>' + growth(1200, 380, "dk", 0) + growth(330, 260, "m", 0).replace("after ", "") + '</div>')
 + sec("Posts that got us noticed", "<p>They got people to notice us. The invites got them to join.</p>", row(*[cell(f"images/tmu-post-{n}.webp", a) for n, a in [("job", "Need a job? flyer offering résumé review, LinkedIn cleanup and alumni introductions"), ("linkedin", "Why you need LinkedIn post"), ("things", "Three things to say in a networking conversation post"), ("finals", "Finals week post")]], label="Four posts"))
 + sec("Bringing professionals in through LinkedIn", "<p>I cold-messaged working professionals on LinkedIn. That is how the network got its first industry contacts, including people at Deloitte, EY and KPMG. They weren’t existing Career Services contacts.</p>", row(cell("images/case-tmu-3.webp", "Students visiting a firm’s conference room", "Students visiting a firm.", r=1.78), cls="row--k"))
 + sec("Turning members into conversations", "<p>We ran one or two events a week, averaging about 20 people. Coffee chats, Zoom calls and 1:1 matches gave students a professional to talk to.</p>", row(cell("images/case-tmu-4.webp", "Students in the library on a video call with a speaker", "A video call with a speaker, in the library."), cell("images/case-tmu-2.webp", "Students watching a presentation in a classroom", "A session on campus."), cls="row--k")),
 ("ModelLab", "../paid-social/"), "How I helped build The Master’s University’s student-professional network from zero to 1,000+ LinkedIn group members in nine months: direct invites, cold outreach and weekly events.", "images/og-tmu.jpg")

def ad(p, alt, k, n, d):
    return cell(p, alt, tag="li", r=0.8, eager=True, body=f'<div class="ab__t"><p>{k}</p><b>{n}</b><dl>' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in d) + "</dl></div>")
rows = [("Market dip", "Nov 25 – Dec 1", "$2.55", "304", "13", "4.3%", "$0.20"), ("Buddy texts", "Nov 22 – 27", "$4.90", "252", "9", "3.6%", "$0.54"), ("Black Friday", "Nov 25 – Dec 1", "$7.60", "942", "26", "2.8%", "$0.29"), ("Text-to-join", "Dec 10 – 13", "$2.90", "3,327", "15", "0.5%", "$0.19"), ("Cheap reach", "Dec 1 – 4", "$4.92", "8,535", "25", "0.3%", "$0.20"), ("Total", "", "$22.87", "13,360", "88", "0.7%", "$0.26")]
table = '<div class="tb tb--w" tabindex="0" role="region" aria-label="Results for every ad"><table><caption class="vh">All five ads, Meta Ads, Nov 22 to Dec 13, 2026</caption><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in ["Ad", "Ran", "Spend", "Views", "Link clicks", "Link CTR", "Cost per click"]) + "</tr></thead><tbody>" + "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows) + "</tbody></table></div>"
case("paid-social", "ModelLab paid social", "Would a market dip get more clicks than a Black Friday promotion?", ["Founder", "Nov – Dec 2026", "$23 test budget", "Facebook and Instagram", '<a class="u" href="https://modellab.hidanielkang.com/" target="_blank" rel="noopener">See the product</a>'],
 row(ad("images/case-paid-blackfriday.webp", "Ad A: a lock screen on Friday with the text: everyone’s spending today. we’re just setting up ur plan", "Black Friday hook, link click rate", "2.8%", [("Cost per click", "$0.29"), ("Link clicks", "26"), ("Views", "942")]), ad("images/case-paid-redday.webp", "Ad B: a lock screen on Monday with the text: market’s down 10% today, totally normal. don’t touch anything", "Market dip hook, link click rate", "4.3%", [("Cost per click", "$0.20"), ("Link clicks", "13"), ("Views", "304")]), tag="ul", cls="row--k ab")
 + note("Same layout, offer and week. Only the messages and the day on the lock screen changed.")
 + sec("The question", "<p>ModelLab is my investing text buddy for beginners. I wanted to know what gets a beginner to stop: a real worry or a holiday. Both ads promoted the same free week.</p>")
 + sec("The hooks got clicks. The page after them got no signups.", '<ul class="ps">' + "".join(f"<li><b>{a}</b><p class='x'>{b}</p></li>" for a, b in [("What happened after the click", "No one signed up on any day the ads were running. The hooks earned clicks, and the clicks didn’t become users."), ("What I’d fix next", "Keep the market dip ad, give both hooks equal budgets, test two versions of the signup page, and judge everything on cost per signup."), ("What the hooks suggest", "The market dip ad got a higher click rate and cheaper clicks. A real worry looks like a stronger opening than a holiday."), ("What limits it", "It comes from 39 clicks in total. Meta also put about three times as much spend behind Black Friday, so the two ads didn’t get equal delivery.")]) + "</ul>")
 + sec("Every ad I ran", "<p>I set the hooks and art direction, made the images with AI, and tagged every link so each ad’s traffic could be told apart. The two cheapest ways to buy views had the lowest click rates.</p><p>The first three ads, chosen for their hooks, averaged 3.2% on $15. All five averaged 0.7%.</p>", table),
 ("ModelLab email", "../email/"), "A $23 Meta ads experiment for ModelLab: a market dip hook against a Black Friday hook, what the results suggest, and what limits them.", "images/og-paid.jpg")
VRNX = ("AI Video Research", "../video-research/")

ps = lambda items: '<ul class="ps">' + "".join(f"<li><b>{a}</b><p class='x'>{b}</p></li>" for a, b in items) + "</ul>"
case("email", "ModelLab email", "A 13-week email series that teaches beginners one way to invest each week.", ["Founder", "Nov 2026 – now", "Klaviyo", "Strategy, voice, design direction, automation"],
 row(cell("images/case-email-welcome.webp", "Welcome email: you’re in, your personalized investing tool", "<b>Welcome.</b> Sends the moment someone joins."), cell("images/case-email-starter.webp", "Starter pack email 1 of 13, explaining index investing", "<b>Starter pack, 1 of 13.</b> One a week, starting a week later."), cell("images/case-email-drop.webp", "Lab Drop email number five: ESG", "<b>Lab Drop.</b> Goes to the whole list when a new model launches."), label="Three emails")
 + nums("", ("14", "emails in the series: one welcome, then 13 weekly"), ("1", "idea in each weekly email, written as a two-minute read"), ("0", "manual sends: Klaviyo runs all of it"))
 + sec("The problem", "<p>Investing sites hand a beginner everything on day one. Most people read none of it. I wanted one idea a week, in the voice of a friend who texts you.</p>")
 + sec("What sends, and why", ps([("Right away: welcome", "Three places to start, so a new subscriber never lands on a blank page."), ("Weeks 1 to 3: index, value, growth", "The ideas a beginner has already heard of come first."), ("Weeks 4 to 10: one style each", "Every email has the same card: the belief, an example portfolio, when it works, and when it struggles."), ("Weeks 11 to 13: putting it together", "Core-satellite, permanent portfolio and all weather show how styles combine."), ("When a new model launches: Lab Drop", "One launch event sends the email at 9 am, and a text to weekly texters.")]))
 + sec("How I built it", "<p>I set the strategy, the order and the voice, then used Claude to draft and code the emails and build the flows in Klaviyo. A campaign needs a person to approve every send, and two drops got stuck as drafts, so I moved launches to an automated flow.</p>")
 + sec("Where it stands", "<p>This shows how the program is built, not how it performs. The list is still only a few people and the weekly series hasn’t reached its first subscriber, so there’s no open or click rate worth quoting.</p><p>Once it grows, I’ll judge it on clicks to a model page and week-four retention, not opens.</p>"),
 VRNX, "A 14-email Klaviyo series for ModelLab: one welcome, 13 weekly lessons and automated launch emails, with the real emails and why each one sends.", "images/og-email.jpg")

vb = [("Cause-driven content", "Clothing handmade by Afghan women, 1.5M views", 26.1), ("Reason to reply", "“Comment SKETCH” for a supplier list, 155K views", 23.8), ("Easy question", "“Which hoodie is your favorite?”, 540K views", 4.0), ("Possible freebie", "A launch giveaway for one follower, 421K views", 4.0), ("Most-viewed comparison", "The most-viewed video in the sample, 8.4M views", 0.5)]
case("video-research", "AI Video Research Pipeline", "The most-viewed videos weren’t the most engaging.", ["Personal research project", "Nov 2026", "166 TikToks and Reels", "Supabase, Firecrawl, Gemini"],
 '<p class="s" style="padding:24px 0 14px">Comments per 1,000 views. Selected examples, each with more than 150K views.</p><ul class="vb">' + "".join(f'<li><div><p><span class="t">{a}</span><br><span class="s">{b}</span></p><b>{n:.1f}</b></div><i style="--w:{n / 26.1 * 100:.1f}%"></i></li>' for a, b, n in vb) + "</ul>" + note("Individual examples, not category averages or evidence of causation.")
 + sec("Views and comments picked two different sets of videos", '<p class="big">0 of 20</p><p style="margin-top:32px">None of the 20 most-viewed videos in my sample were among the top 20 by comment rate. They averaged 0.4 comments per 1,000 views. If I had picked examples by view count, I would have copied the wrong videos.</p>')
 + sec("How I chose and measured 166 videos", "<p>I built a tool to study what makes people answer a short video.</p>" + '<div class="tb"><table><caption class="vh">Where the sample came from</caption><tbody>' + "".join(f'<tr class="n"><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in [("“Brand launch” searches, TikTok and Instagram", 111), ("“Gym motivation” searches, TikTok", 32), ("Posts I had saved myself", 13), ("Clips about one streamer", 10)]) + '</tbody></table></div><ul class="ps" style="margin-top:40px">' + "".join(f"<li><b>{a}</b><p class='x'>{b}</p></li>" for a, b in [("What engagement means here", "Comment rate: comments divided by views, times 1,000. Ten videos had no public view count, so I left them out of the rankings."), ("The 104M views aren’t mine", "They are the combined views of other people’s videos in the sample."), ("The limits", "This is a sample of topics I was curious about, not of all short video. A small video can also post a high rate from a handful of comments, which is why the examples above are all large ones. Gemini logged the hook and format of 46 of the videos.")]) + "</ul>")
 + sec("What it changes in how I’d plan content", '<ul class="ps">' + "".join(f"<li><b>{a}</b><p class='x'>{b}</p></li>" for a, b in [("Start with the reply", "Decide what people should say underneath before writing the post."), ("Give a reason to comment", "A specific prompt, like a word that gets them something, over “thoughts?”"), ("Report both numbers", "Track comment rate next to views, so a big number doesn’t hide a quiet post.")]) + '</ul><p class="s" style="margin-top:32px"><a class="u" href="../../writing/views-arent-the-point/" style="color:var(--ink)">Read the full article</a></p>'),
 ("JC in Me", "../jc-in-me/"), "A study of 166 TikToks and Reels: none of the 20 most-viewed were in the top 20 by comment rate. How I sampled, measured and would use it.", "images/og-vr.jpg", title="Video Research")

# ---------- about
jobs = [("Growth Marketing Intern", "Mai Pilates", "Planning a 6-month launch across 6 channels", "Dec 2026 – now", ""), ("Founder", "ModelLab", "Investing library + AI text buddy", "Nov 2026 – now", "../work/paid-social/"), ("Lead Service Specialist", "Fitness 19", "35 sold in December, #1 in club", "Sep 2026 – now", "../work/fitness-19/"), ("Social Media Manager", "JC in Me", "155K+ organic views", "Sep 2025 – Jun 2026", "../work/jc-in-me/"), ("Co-founder &amp; Director of Marketing", "TMU Business Network", "0 to 1,000+ in LinkedIn group", "Sep 2025 – May 2026", "../work/tmu-business-network/"), ("Student Recruitment Associate", "The Master’s University", "1,000+ calls to leads for early enrollment sign-ups", "Jan – Apr 2026", "")]
def job(r, c, k, d, h):
    t, e = (f'a href="{h}"', "a") if h else ("div", "div")
    return f"<li><{t}><b>{c}<em>{r}</em></b><span>{k}</span><i>{d}</i></{e}></li>"
skills = [("Marketing", "Social media strategy, short-form video, community management, creator seeding, reporting"), ("Sales", "Outbound calling, lead qualification, cold outreach, consultative selling"), ("Tools", "Meta Ads Manager, Klaviyo, HubSpot, Figma, Canva, CapCut, Excel"), ("AI", "Claude, ChatGPT, Gemini video analysis, Gamma"), ("Certifications", "Google Ads Search, HubSpot Inbound Marketing, HubSpot Social Media Marketing, NASM CPT"), ("Languages", "English, Korean")]
page("about/index.html", "About — Daniel Kang", "About Daniel Kang, a marketer who can sell: #1 in club membership sales, 155K+ organic views in 90 days, and a campus LinkedIn group grown from 0 to 1,000+ members.", f'''<main class="w pg qu" id="main" tabindex="-1"><h1 class="pg__h">i’m daniel!</h1>
<div class="abt"><div class="abt__x t">
<p>I’m a <b>social media marketer, closer, and travel enthusiast</b> living in the Bay Area, California. Everything I do comes down to solving two questions: <b>what draws people in</b>, and <b>what makes them say yes</b> once they’re there.</p>
<p>Right now, I’m the <b>Growth Marketing Intern at Mai Pilates</b>, a startup for Pilates grip socks. I work alongside the owner on the launch, from product sourcing to end-to-end social media management.</p>
<p>I also ran the Instagram for <a class="u" href="../work/jc-in-me/">JC in Me</a>, a boutique in Santa Clarita, and co-founded the <a class="u" href="../work/tmu-business-network/">TMU Business Network</a> with two classmates. We grew it to <b>over 80% of the student population</b>.</p>
<p>I’ve worked the other end too. At <a class="u" href="../work/fitness-19/">Fitness 19</a>, I <b>led my club in membership sales</b> in December, up from #2 in November. I always begin with discovery and end by matching product to needs.</p>
<p>I graduate from The Master’s University in May 2027 with a B.A. in Interdisciplinary Studies (Business Marketing and Biology). I speak <b>English and Korean</b>, am a NASM-certified trainer, and make house music in FL Studio.</p>
<p class="abt__m"><button class="u" type="button" data-mail aria-label="Copy email address {MAIL}">{MAIL}</button></p></div>
<figure>{img("images/about-portrait-seoul.webp", "Daniel from behind in a white Acne Studios jacket, taking a mirror photo in a fitting room", True)}<figcaption class="s">Seoul, South Korea</figcaption></figure></div>
<section class="sc" id="experience"><h2>Experience</h2><div><ol class="xp">{"".join(job(*j) for j in jobs)}</ol></div></section>
<section class="sc" id="skills"><h2>Skills</h2><div><dl class="sk">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in skills)}</dl></div></section>
<section class="sc" id="kind-words"><h2>Kind words</h2><div class="kw"><blockquote><p class="h">“Daniel is remarkably creative, but equally practical.”</p><cite class="s">Leslie Bess, owner of JC in Me</cite></blockquote><blockquote><p class="h">“Daniel’s main professional strength is his ability to take initiative.”</p><cite class="s">Dr. K, owner of HK Animal Hospital, where I interned</cite></blockquote><p><a class="u" href="../recommendations/">Read the recommendations</a></p></div></section>
<section class="sc" id="travel"><h2>Travel</h2><div><p>I love seeing the world through other people’s eyes.</p></div><div class="full full--c">{swipe}</div></section></main>''', here="about")

# ---------- recommendations: the full letters, word for word
RECS = [
 {"name": "Leslie Bess", "role": "Owner, JC in Me", "close": "Love JC in Me &amp; Sincerely,", "text": [
  "I had the pleasure of working with Daniel as our Social Media Manager at JC in Me, where he handled everything end-to-end: strategy, content creation, design, and posting.",
  "What makes Daniel truly stand out is that he works like an owner. He doesn’t wait to be told what to do - he brings fresh ideas, takes feedback quickly, and continuously refines his work until it’s right. He understood our brand voice and target audience rapidly, and every piece of content he created felt completely true to who we are.",
  "Daniel is remarkably creative, but equally practical. He focuses on what will genuinely connect with people and drive action, not just what looks good visually. Beyond his technical skills, he is a clear communicator, highly dependable, and an absolute pleasure to work with.",
  "If you are hiring for a marketing, social media, or brand role, Daniel will bring energy, initiative, and genuine care for results. I recommend him without hesitation."]},
 {"name": "Dr. K", "role": "Owner, HK Animal Hospital", "close": "Sincerely,", "text": [
  "This letter confirms that Daniel Kang completed 120 hours as a Veterinary Intern with HK Animal Hospital from May to July. As the on-site supervisor, I am pleased to give the following performance appraisal for Daniel and his faculty advisor.",
  "Daniel’s main professional strength is his ability to take initiative. He did not wait to be told what to do next. He looked for ways to improve our processes and brought forward ideas that were practical and well thought out. His communication skills are strong in both written and verbal settings, and he adjusted his tone easily whether he was speaking with team members, clients, or customers. He also showed a good understanding of how decisions connect to business outcomes, which is uncommon for an intern at his stage.",
  "In terms of areas for growth, Daniel sometimes takes on more responsibilities at once than he can comfortably manage, which on occasion stretched his timelines on lower-priority tasks. He would benefit from setting priorities earlier in a project and checking in sooner when a deadline is at risk. He is also very detail-driven in his own work and could continue developing his confidence in delegating and trusting collaborative input. These are normal areas of development for a young professional, and Daniel was receptive to feedback each time it was given.",
  "Daniel was consistently reliable throughout his internship. He arrived on time, met his commitments, and followed through on assigned tasks without needing repeated reminders. When issues arose, he communicated them directly rather than allowing them to go unaddressed. I was able to trust him with independent work and with representing our organization professionally in front of others.",
  "Furthermore, Daniel demonstrated a strong interest in communicating with clients and building positive relationships with customers. He interacted with clients easily and professionally, listened attentively, and communicated information clearly and respectfully. His strong interpersonal and customer communication skills were a valuable asset to our organization.",
  "Daniel’s professional character is excellent. He is respectful, humble, and coachable, and he treated everyone he worked with courteously. He showed integrity in his work, took ownership of his mistakes, and kept a positive attitude even during busy periods. He was a valued member of our team, and I am confident he will be successful in his future career."]},
]
# One centered column, after getcoleman.com/cv: what people say, what kind of work and for whom, LinkedIn. SAID picks the lines, word for word: a number points to the letter in RECS (the line opens it), text is the signature
SAID = [("I recommend him without hesitation.", 0), ("Daniel’s main professional strength is his ability to take initiative.", 1), ("It’s almost as if this guy never catches a break especially with the amount of units he takes per semester.", "From a peer, on LinkedIn")]
KINDS = [("Social media", "JC in Me, Mai Pilates, TMU Business Network"), ("Paid ads and email", "ModelLab"), ("Campaign concepts", "[solidcore], Bloom Nutrition, Fieldnote"), ("Sales", "Fitness 19, The Master’s University")]
for q, k in SAID: assert isinstance(k, str) or any(q in x for x in RECS[k]["text"]), q
def said(q, k):
    if isinstance(k, str): return f'<li><blockquote>“{q}”</blockquote><p>{k}</p></li>'
    r = RECS[k]; body = "".join(f"<p>{x}</p>" for x in ["To Whom It May Concern,"] + r["text"] + [f'{r["close"]}<br>{r["name"]}'])
    return f'<li><details class="rc__l"><summary><span class="rc__q">“{q}”</span><span class="rc__b">{r["name"]} – {r["role"]}</span><span class="vh">Read the full letter</span></summary><blockquote>{body}</blockquote></details></li>'
IN = '<svg viewBox="0 0 24 24" width="24" height="24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3zM9.5 9.75h3.83v1.54h.05c.53-.95 1.84-1.95 3.78-1.95 4.04 0 4.79 2.5 4.79 5.76V21h-4v-5.2c0-1.24-.02-2.84-1.83-2.84-1.84 0-2.12 1.35-2.12 2.75V21h-4z"/></svg>'
page("recommendations/index.html", "Recommendations — Daniel Kang", "What the people I’ve worked for say about working with me.", f'''<main class="w pg qu rc" id="main" tabindex="-1"><h1 class="pg__h">recommendations</h1>
<ul class="rc__c">{"".join(said(*x) for x in SAID)}</ul>
<dl class="rc__c">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in KINDS)}</dl>
<p class="rc__in"><a href="https://www.linkedin.com/in/danielkanggg" target="_blank" rel="noopener" aria-label="LinkedIn">{IN}</a></p></main>''', here="recommendations")

# ---------- essays
def lede(e, most=330):   # whole sentences only, so a preview never stops mid-word
    out = ""
    for x in re.split(r"(?<=[.”])\s+(?=[A-Z])", re.sub(r"<[^>]+>", "", re.search(r"<p[^>]*>(.*?)</p>", e["body"], re.S).group(1)).strip()):
        if out and len(out) + len(x) > most: break
        out += (" " if out else "") + x
    return out
li = "".join(f'<li><a href="{k}/"><span class="s">{e["meta"][0]}, {e["meta"][1]}</span><span class="h">{e["h"]}</span><span class="s">{e["sub"][0].upper() + e["sub"][1:]}</span><span class="x">{lede(e)}</span><span class="go">read</span></a></li>' for k, e in ES.items())
page("writing/index.html", "Essays — Daniel Kang", "Short notes by Daniel Kang on social media marketing, creators and sales.", f'<main class="w pg" id="main" tabindex="-1"><h1 class="pg__h">essays</h1><ul class="es">{li}</ul></main>', here="essays")
ks = list(ES)
for i, k in enumerate(ks):
    e, n = ES[k], ks[(i + 1) % len(ks)]
    body = re.sub(r"</div>\s*<p class=\"lbl post__next\">.*", "", e["body"], flags=re.S)
    page(f"writing/{k}/index.html", e["title"], e["desc"], f'''<main class="w pg" id="main" tabindex="-1"><div class="ar"><article><h1 class="pg__h">{e["h"]}</h1><p class="s ar__m">{e["sub"][0].upper() + e["sub"][1:]}<br>{e["meta"][0]}, {e["meta"][1]}</p><div class="ar__b">{body}</div></article>
<a class="nx" href="../{n}/"><span class="s">next</span><span class="h go">{ES[n]["h"]}</span></a></div></main>''', here="essays")

# ---------- beyond
life = [("ramallah", "Two people talking in the shade of a workshop on a Ramallah side street", "Neighborhood work, Ramallah", "Serving alongside local families and shop owners on a community service trip."), ("olives", "Walking in Jerusalem at sunset", "Mount of Olives, Jerusalem", "Walking through the old city at sunset on a service trip."), ("uji-bridge", "Daniel on a bridge in Uji", "Uji Bridge, Japan", "The river town that made Japan’s matcha famous."), ("cafe-hopping", "Matcha from Wabicha café", "Wabicha, Osaka", "Following matcha from its source to a modern Osaka tea bar."), ("yummy-matcha", "Daniel and friends with matcha and soft serve", "Soft serve, Palo Alto", "Field research on the matcha craze."), ("nara-deer", "Feeding deer in Nara", "Feeding the deer, Nara", "Over a thousand deer roam Nara Park, protected as a national natural monument.")]
L = [cell(f"images/life-{n}.webp", a, f"<b>{t}</b><span>{x}</span>", eager=i < 2) for i, (n, a, t, x) in enumerate(life)]
page("beyond/index.html", "Beyond — Daniel Kang", "Beyond work: Ramallah, Jerusalem, Uji, Osaka, Nara and the Bay Area.", f'<main class="w pg" id="main" tabindex="-1"><div class="by"><h1 class="pg__h">beyond</h1><p class="t">The places and communities that shape how I see people, brands and what makes something worth showing up for.</p>{row(*L[:3], cls="")}{row(*L[3:], cls="")}<figure class="by__f"><video src="{{}}media/last-train.mp4?v={v("media/last-train.mp4")}" poster="{{}}images/last-train-first.webp?v={v("images/last-train-first.webp")}" width="1080" height="1920" controls playsinline preload="none" aria-label="A painted summer train platform. A small train passes, then the bench is empty again."></video><figcaption class="s"><b>Last Train</b><span>A 15-second film I made. Best with sound.</span></figcaption></figure></div></main>', here="beyond")
page("404.html", "Page not found — Daniel Kang", "This page moved or never existed.", f'<main class="w pg nf" id="main" tabindex="-1"><h1 class="pg__h">this page moved or never existed.</h1><p class="me__l"><a class="u" href="/work/">see the work</a><a class="u" href="/{CV}" target="_blank" rel="noopener">résumé</a><a class="u" href="/">home</a></p></main>')
# [solidcore] and Fieldnote are hand-made pages that link the résumé too: keep its number the same as CV
for p in ("work/solidcore/index.html", "work/fieldnote/index.html"):
    f = R / p; f.write_text(re.sub(r"assets/Daniel-Kang-Resume\.pdf\?v=\d+", CV, f.read_text()))
print("built")

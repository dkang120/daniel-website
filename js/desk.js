/* The desk: scale the stage to the window, open objects in the sheet, remember what's been opened.
   Every fact here comes from the case pages, About, Core Values or Recommendation. */
(function () {
  var desk = document.querySelector('.desk'); if (!desk) return;
  var wrap = desk.querySelector('.desk__wrap'), stage = desk.querySelector('.desk__stage');
  var sheet = document.querySelector('.sheet'), slot = sheet.querySelector('[data-sheet]');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var W = 1440, H = 896, mq = window.matchMedia('(min-width: 1008px)');

  function fit() {
    if (!mq.matches) { stage.style.transform = ''; wrap.style.width = wrap.style.height = ''; return; }
    var hh = (document.getElementById('header') || {}).offsetHeight || 60;
    var k = Math.min((window.innerWidth - 40) / W, (window.innerHeight - hh - 30) / H, 1.2);
    k = Math.max(k, 0.62);
    stage.style.transform = 'scale(' + k + ')';
    wrap.style.width = W * k + 'px'; wrap.style.height = H * k + 'px';
  }
  fit(); window.addEventListener('resize', fit);
  requestAnimationFrame(function () { requestAnimationFrame(function () { desk.classList.remove('is-pre'); }); });

  var CASE = '../work/';
  var D = {
    modellab: { kind: 'On the laptop', title: 'ModelLab', role: 'Founder · product, growth and lifecycle · Nov 2026 to now',
      media: { video: '../media/modellab-loop.mp4', poster: '../images/thumb-modellab-site.webp?v=1' },
      lede: 'A beginner-investing product I built: a plain-language model library, guided tools and an AI text buddy for people building their first $1,000.',
      facts: [['3.1%', 'click-through on two small Meta hook tests ($14.52), against a 1.9% benchmark'], ['50+', 'SEO landing pages live'], ['13', 'week email series in Klaviyo']],
      links: [['Read the case study', CASE + 'modellab/', 1], ['Open ModelLab', 'https://modellab.hidanielkang.com/', 0, 1]], rel: 'side' },
    jc: { kind: 'On the phone', title: 'JC in Me', role: 'Social media manager (solo) · 2025–26',
      media: { img: '../images/case-jc-11.webp?v=2', fit: 1 },
      lede: 'I ran the Instagram for JC in Me, a faith-based gift shop in Newhall, CA, end to end: strategy, content, design and posting.',
      facts: [['155K+', 'views in the last 90 days (+400%)'], ['1,000+', 'followers (+29%)'], ['69%', 'of views from people who didn’t follow yet']],
      quote: ['He understood our brand voice and target audience rapidly, and every piece of content he created felt completely true to who we are.', 'Leslie Bess, owner'],
      links: [['Read the case study', CASE + 'jc-in-me/', 1]], rel: 'letters' },
    f19: { kind: 'The membership card', title: 'Fitness 19', role: 'Lead Service Specialist (sales) · Dublin, CA · Sep 2026 to now',
      media: { img: '../images/case-f19-1.webp?v=2' },
      lede: 'Every prospective member starts at the front desk. I give the facility tour and run the sales conversation through to the close, mostly by finding the real objection behind the first one.',
      facts: [['60%', 'of the tours I gave closed'], ['15', 'memberships sold a month'], ['188%', 'of the monthly sales target']],
      links: [['Read the case study', CASE + 'fitness-19/', 1]], rel: 'tmu' },
    tmu: { kind: 'The event badge', title: 'TMU Business Network', role: 'Co-founder · Director of Marketing · Mar 2026 to now',
      media: { img: '../images/case-tmu-1.webp' },
      lede: 'I co-founded my university’s official networking society with two classmates and Career Services. It grew from zero, mainly through direct student invites.',
      facts: [['1,000+', 'members'], ['1–2', 'events a week, about 20 people each'], ['10+', 'students matched with Deloitte, EY and KPMG']],
      links: [['Read the case study', CASE + 'tmu-business-network/', 1]], rel: 'jc' },
    side: { kind: 'The folder', title: 'Side projects', role: 'Things I made on my own time',
      media: { img: '../images/thumb-fieldnote.webp?v=3' },
      lede: 'Fieldnote is a fresh-filled cologne concept with a live pre-launch storefront. The Bloom Nutrition deck is spec work: a social and paid campaign I wrote to show how I think, not client work.',
      facts: [['Fieldnote', 'brand, positioning and a live storefront'], ['Bloom', 'spec social and paid campaign, 24 slides']],
      links: [['Fieldnote case study', CASE + 'fieldnote/', 1], ['Bloom spec deck (PDF)', '../assets/Bloom-Spec-Daniel-Kang.pdf', 0, 1]], rel: 'modellab' },
    resume: { kind: 'The résumé', title: 'Résumé', role: 'Two pages: skills, experience and education',
      media: { img: '../images/desk-resume.webp', fit: 1 },
      lede: 'Marketing, community and sales roles, plus the credentials behind them.',
      facts: [['Google Ads', 'Search certification'], ['HubSpot', 'Inbound and Social Media Marketing'], ['NASM', 'Certified Personal Trainer'], ['EN / KR', 'English and Korean']],
      links: [['Download the PDF', '../assets/Daniel-Kang-Resume.pdf?v=11', 1, 1], ['Experience, role by role', '../experience/', 0]], rel: 'contact' },
    photos: { kind: 'The photos', title: 'Outside work', role: 'Travel and culture, café hopping, lifting and golf, and making house music',
      media: { grid: ['../images/life-nara-deer.webp', '../images/life-osaka-street.webp', '../images/life-olives.webp', '../images/life-yummy-matcha.webp'] },
      lede: 'The places I travel shape how I market: I notice what makes a room, a brand or a post feel worth showing up for.',
      links: [['See the gallery', '../beyond/', 1]], rel: 'values' },
    values: { kind: 'The journal', title: 'What I care about', role: 'A few lines I try to live by',
      lede: '',
      facts: [['', 'Be the least important person in the room.'], ['', 'Be humble enough to learn from anyone, but strong enough to stand for what you believe.'], ['', 'Money ≠ wealth. True wealth comes from relationships.'], ['', 'Mistakes only prove you are trying.'], ['', 'Starting today is always better than never starting.']],
      links: [['All of them', '../core-values/', 1]], rel: 'photos' },
    letters: { kind: 'The envelope', title: 'Letters of recommendation', role: 'From people I have worked for',
      lede: '',
      quote: ['Daniel is remarkably creative, but equally practical.', 'Leslie Bess, JC in Me'],
      quote2: ['Daniel’s main professional strength is his ability to take initiative.', 'Dr. K, owner, HK Animal Hospital'],
      links: [['Read the letters', '../recommendation/', 1]], rel: 'resume' },
    contact: { kind: 'The business card', title: 'Say hi', role: 'Based in the Bay Area. Open to remote, hybrid or in-person roles.',
      lede: 'The fastest way to reach me is email. I reply within a day.',
      links: [['Email me', 'mailto:kangd4u@gmail.com', 1], ['LinkedIn', 'https://www.linkedin.com/in/danielkanggg', 0, 1], ['Contact form', '../connect/', 0]], rel: 'resume' }
  };
  var ORDER = Object.keys(D);
  var LABEL = { modellab: 'the laptop', jc: 'the phone', f19: 'the membership card', tmu: 'the event badge', side: 'the folder', resume: 'the résumé', photos: 'the photos', values: 'the journal', letters: 'the envelope', contact: 'the business card' };

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function render(id) {
    var d = D[id], h = '<p class="sheet__kind">' + esc(d.kind) + '</p><h2 id="sheet-t">' + esc(d.title) + '</h2><p class="sheet__role">' + esc(d.role) + '</p>';
    var m = d.media;
    if (m && m.video) h += '<div class="sheet__media"><video muted loop playsinline autoplay poster="' + m.poster + '"><source src="' + m.video + '" type="video/mp4"></video></div>';
    else if (m && m.grid) h += '<div class="sheet__media sheet__media--grid">' + m.grid.map(function (s) { return '<img src="' + s + '" alt="" loading="lazy">'; }).join('') + '</div>';
    else if (m && m.img) h += '<div class="sheet__media' + (m.fit ? ' sheet__media--fit' : '') + '"><img src="' + m.img + '" alt="" loading="lazy"></div>';
    if (d.lede) h += '<p class="sheet__lede">' + esc(d.lede) + '</p>';
    if (d.facts) h += '<ul class="sheet__facts">' + d.facts.map(function (f) { return f[0] ? '<li><b>' + esc(f[0]) + '</b><span>' + esc(f[1]) + '</span></li>' : '<li class="t"><span>' + esc(f[1]) + '</span></li>'; }).join('') + '</ul>';
    [d.quote, d.quote2].forEach(function (q) { if (q) h += '<blockquote class="sheet__q">“' + esc(q[0]) + '”<cite>' + esc(q[1]) + '</cite></blockquote>'; });
    h += '<div class="sheet__act">' + d.links.map(function (l) { return '<a href="' + l[1] + '"' + (l[2] ? ' class="is-main"' : '') + (l[3] ? ' target="_blank" rel="noopener"' : '') + ' data-link="' + esc(l[0]) + '">' + esc(l[0]) + '</a>'; }).join('') + '</div>';
    if (d.rel) h += '<p class="sheet__rel">Also on the desk: <button type="button" data-open="' + d.rel + '">' + esc(D[d.rel].title) + ', on ' + LABEL[d.rel] + '</button></p>';
    slot.innerHTML = h;
  }

  var KEY = 'dk-desk-seen', seen = {};
  try { seen = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { seen = {}; }
  var countEl = desk.querySelector('[data-count]');
  function paint() {
    var n = 0;
    ORDER.forEach(function (id) { var o = desk.querySelector('.obj[data-open="' + id + '"]'); if (seen[id]) { n++; if (o) o.classList.add('is-seen'); } });
    if (!countEl) return;
    if (!n) { countEl.textContent = 'Ten things on this desk. Open any of them.'; return; }
    countEl.innerHTML = n === ORDER.length ? 'You’ve opened everything on the desk. Thanks for looking around.' : 'You’ve opened ' + n + ' of ' + ORDER.length + ' things on the desk.';
    if (n) { var b = document.createElement('button'); b.type = 'button'; b.textContent = 'tidy up'; b.addEventListener('click', function () { seen = {}; try { localStorage.removeItem(KEY); } catch (e) {} desk.querySelectorAll('.is-seen').forEach(function (o) { o.classList.remove('is-seen'); }); paint(); }); countEl.appendChild(document.createTextNode(' ')); countEl.appendChild(b); }
  }
  paint();

  function track(ev, props) { try { if (window.posthog && posthog.capture) posthog.capture(ev, props); } catch (e) {} }
  var opener = null;
  function open(id, from) {
    if (!D[id]) return;
    render(id);
    if (!sheet.open) { opener = from || document.activeElement; sheet.showModal(); }
    sheet.scrollTop = 0;
    seen[id] = 1; try { localStorage.setItem(KEY, JSON.stringify(seen)); } catch (e) {}
    paint();
    if (history.replaceState) history.replaceState(null, '', '#' + id);
    track('desk_object_open', { object: id });
    var x = sheet.querySelector('.sheet__x'); if (x) x.focus({ preventScroll: true });
  }
  function close() { if (sheet.open) sheet.close(); }
  sheet.addEventListener('close', function () {
    slot.innerHTML = '';
    if (history.replaceState) history.replaceState(null, '', location.pathname + location.search);
    if (opener && opener.focus) opener.focus({ preventScroll: true });
  });
  sheet.addEventListener('click', function (e) { if (e.target === sheet || e.target.hasAttribute('data-close')) close(); });

  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-open]');
    if (t) { e.preventDefault(); open(t.getAttribute('data-open'), sheet.open ? opener : t); return; }
    var l = e.target.closest && e.target.closest('[data-link], [data-track]');
    if (l) track('desk_link_click', { link: l.getAttribute('data-link') || l.getAttribute('data-track'), from: (location.hash || '').slice(1) || 'notebook' });
  });

  var id0 = (location.hash || '').slice(1); if (D[id0]) open(id0);

  /* matcha: there for no reason */
  var cup = desk.querySelector('.mt');
  if (cup) cup.addEventListener('click', function () { var on = !cup.classList.contains('is-on'); cup.classList.toggle('is-on', on); cup.setAttribute('aria-pressed', on); if (on) track('desk_matcha', {}); });
})();

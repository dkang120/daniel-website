/* Opening, campaign rows, closing billboard, gallery, swipe dots, phone menu, email copy, video play. No layout depends on this file: without it the opening sits still and open. */
(function () {
  var D = document, R = D.documentElement, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, p) { return (p || D).querySelector(s); }, clamp = function (v) { return Math.max(0, Math.min(1, v)); };
  var ease = function (x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  function sb() { R.style.setProperty('--sb', innerWidth - R.clientWidth + 'px'); }

  /* opening. Desktop: two lines part, the strip between them grows, then runs sideways as you scroll. Phone: the lines part once around a swipe. */
  var op = $('.op'), O = op && { st: $('.op__st'), a: $('.op__a'), b: $('.op__b'), s: $('.op__s'), r: $('.op__r'), hd: $('.hd') }, shut = 0, phone = matchMedia('(max-width:800px)'), still = true;
  function size() {
    sb(); if (!O) return;
    if (still) { op.style.height = ''; [O.a, O.b, O.s, O.r].forEach(function (x) { x.style.cssText = ''; }); return draw(); }
    O.H = O.st.offsetHeight; O.h = O.hd.offsetHeight; O.la = O.a.offsetHeight + (O.a.offsetTop - O.h); O.lb = O.b.offsetHeight;
    O.end = Math.min(O.H - O.h - 24, 640); O.first = O.H * .5; O.s.style.top = O.H - O.end + 'px'; O.s.style.bottom = 0;
    O.over = Math.max(0, O.r.scrollWidth - R.clientWidth); O.run = O.over * .7; op.style.height = calm ? '' : O.H + O.first + O.run + 'px'; draw();
  }
  function draw() {
    if (!O) return;
    if (still) {
      var k = shut * O.s.offsetHeight / 2; O.a.style.transform = k ? 'translate3d(0,' + k + 'px,0)' : ''; O.b.style.transform = k ? 'translate3d(0,' + -k + 'px,0)' : ''; O.s.style.clipPath = k ? 'inset(' + k + 'px 0)' : ''; return;
    }
    var y = scrollY, e = calm ? 0 : clamp(y / O.first), pad = (O.H - O.h - O.end) / 2, top = O.h + O.la + (pad - O.la) * e, bot = O.lb + (pad - O.lb) * e, half = shut * (O.H - O.h - O.la - O.lb) / 2;
    O.a.style.transform = 'translate3d(0,' + (half - (O.la + 20) * e) + 'px,0)'; O.b.style.transform = 'translate3d(0,' + (O.lb * e - half) + 'px,0)';
    O.s.style.top = top + 'px'; O.s.style.bottom = bot + 'px'; O.s.style.clipPath = shut ? 'inset(' + half + 'px 0)' : '';
    O.r.style.transform = calm ? '' : 'translate3d(' + -clamp((y - O.first * .35) / (O.run + O.first * .65)) * Math.max(0, O.r.scrollWidth - R.clientWidth) + 'px,0,0)';
  }
  var due = 0; function tick() { if (!due && !still) due = requestAnimationFrame(function () { due = 0; draw(); }); }
  if (O) {
    addEventListener('scroll', tick, { passive: true }); addEventListener('resize', size); size();
    if (D.fonts && D.fonts.ready) D.fonts.ready.then(size); addEventListener('load', size);
    if (calm && !still) O.s.style.overflowX = 'auto';
    /* fresh landing: the line starts closed and parts by itself */
    var nav = (performance.getEntriesByType('navigation')[0] || {}).type, inside = false;
    try { inside = D.referrer && new URL(D.referrer).origin === location.origin; } catch (e) {}
    if (!calm && !location.hash && nav !== 'back_forward' && !inside && scrollY < 5) {
      shut = 1; draw(); R.classList.remove('wait');
      var t0 = 0, part = function () { sb(); setTimeout(function () { requestAnimationFrame(function go(n) { t0 = t0 || n; var k = clamp((n - t0) / 1150); shut = 1 - ease(k); draw(); if (k < 1) requestAnimationFrame(go); }); }, 650); };
      if (R.classList.contains('film')) addEventListener('filmend', function () { size(); part(); }, { once: true }); else part();   /* the film plays first */
    } else R.classList.remove('wait');
    O.r.addEventListener('focusin', function (e) {          /* keyboard: bring the focused piece on screen */
      if (calm || still) return; var a = e.target.closest('a'), x = a.offsetLeft / Math.max(1, O.r.scrollWidth - R.clientWidth);
      if (a.matches(':focus-visible')) { scrollTo(0, O.first * .35 + clamp(x - .03) * (O.run + O.first * .65)); O.s.scrollLeft = 0; }
    });
  } else sb();

  /* closing billboard: fit the photo, name the company from ?for=, switch the lamps on when it comes into view */
  var bb = $('.bb'); if (bb) {
    var bi = $('.bb__in'), bh = $('.bb__h span'), who = /[?&]for=([a-z0-9-]{2,24})(&|$)/i.exec(location.search);
    try { if (who) sessionStorage.setItem('for', who[1]); who = who ? who[1] : sessionStorage.getItem('for'); } catch (e) { who = who && who[1]; }
    var fit = function () {
      var w = bb.clientWidth, h = bb.clientHeight, small = innerWidth <= 600, k = small ? w / 1250 : Math.max(w / 2400, h / 1400);
      bi.style.setProperty('--k', k); bi.style.setProperty('--y', small ? '0px' : (h - 1400 * k) * .4 + 'px');
      bh.parentNode.style.fontSize = ''; if (bh.offsetWidth > 1430) bh.parentNode.style.fontSize = Math.floor(262 * 1430 / bh.offsetWidth) + 'px';
    };
    if (who) bh.textContent = 'hiring, ' + who.toLowerCase().replace(/-+/g, ' ').trim() + '?';
    fit(); addEventListener('resize', fit); if (D.fonts && D.fonts.ready) D.fonts.ready.then(fit);
    if (!calm && window.IntersectionObserver) { bb.classList.add('off'); var bo = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { bo.disconnect(); setTimeout(function () { bb.classList.replace('off', 'lit'); }, 350); } }, { threshold: .55 }); bo.observe(bb); }
  }

  /* campaign rows: one open at a time */
  var os = $('.opens'); if (os) {
    var rows = [].slice.call(os.children), pool = $('.opn--bl'), run = 0;
    var wave = function (l, p) { var a = [], n = 36, i; for (i = 0; i <= n; i++) a.push((i / n * 100).toFixed(1) + '% ' + (l + Math.sin(i / 3.4 + p) * 3 + Math.sin(i / 1.5 - p * 1.4) * 1.3).toFixed(2) + '%'); return 'polygon(' + a.join() + ',100% 101%,0 101%)'; };
    var rise = function () { var id = ++run, t0 = 0; if (calm) return; requestAnimationFrame(function go(n) { if (id !== run) return; t0 = t0 || n; var t = (n - t0) / 1000, l = function (s, d) { return 108 - 120 * (1 - Math.pow(1 - clamp((t - s) / d), 3)); };
      pool.style.setProperty('--w1', wave(l(.1, 1.5), t * 4)); pool.style.setProperty('--w2', wave(l(.5, 1.7), t * 3.4 + 1)); if (t < 2.3) requestAnimationFrame(go); else { pool.style.removeProperty('--w1'); pool.style.removeProperty('--w2'); } }); };
    var show = function (li) { if (li.classList.contains('on')) return; rows.forEach(function (x) { x.classList.toggle('on', x === li); }); if (li.contains(pool)) rise(); };
    rows.forEach(function (li) { li.addEventListener('mouseenter', function () { if (!phone.matches) show(li); }); li.addEventListener('focusin', function () { show(li); }); });
    if (window.IntersectionObserver) {
      var oe = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { oe.disconnect(); os.querySelectorAll('img').forEach(function (x) { x.loading = 'eager'; }); } }, { rootMargin: '900px' }); oe.observe(os);
      if (!calm) { os.classList.add('pre'); var op1 = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { op1.disconnect(); os.classList.remove('pre'); } }, { rootMargin: '0px 0px -38% 0px' }); op1.observe(os); }
    }
    var od = 0; addEventListener('scroll', function () { if (od || !phone.matches || os.contains(D.activeElement)) return; od = requestAnimationFrame(function () { od = 0; var y = os.getBoundingClientRect().top / innerHeight; if (y < 1 && y > -.6) show(rows[y > .4 ? 0 : y > .2 ? 1 : 2]); }); }, { passive: true });
  }

  /* photos of daniel: click through */
  var gal = $('.gal');
  if (gal) gal.addEventListener('click', function () {
    var im = [].slice.call(gal.children), i = im.findIndex(function (x) { return x.classList.contains('on'); }), n = im[(i + 1) % im.length], after = im[(i + 2) % im.length];
    [n, after].forEach(function (x) { if (x.dataset.src) { x.src = x.dataset.src; x.removeAttribute('data-src'); } });
    im[i].classList.remove('on'); n.classList.add('on'); im[i].setAttribute('aria-hidden', 'true'); n.removeAttribute('aria-hidden');
    $('#gal-p').textContent = n.dataset.place; $('#gal-n').textContent = (i + 1) % im.length + 1 + ' / ' + im.length;
  });

  /* phone: dots under every swipe */
  D.querySelectorAll('.sw').forEach(function (r) {
    var n = r.children.length; if (n < 2) return;
    var d = D.createElement('div'); d.className = 'dots'; d.setAttribute('aria-hidden', 'true'); d.innerHTML = new Array(n + 1).join('<i></i>'); d.firstChild.className = 'on'; r.after(d);
    r.addEventListener('scroll', function () { var i = Math.round(r.scrollLeft / (r.scrollWidth / n)); [].forEach.call(d.children, function (x, k) { x.className = k === i ? 'on' : ''; }); }, { passive: true });
  });

  /* phone menu */
  var mn = $('.mn'); if (mn) {
    mn.addEventListener('toggle', function () { R.style.overflow = mn.open ? 'hidden' : ''; });
    mn.addEventListener('click', function (e) { if (e.target.closest('a')) mn.open = false; });
    D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && mn.open) { mn.open = false; $('summary', mn).focus(); } });
    phone.addEventListener('change', function () { mn.open = false; });
    addEventListener('pagehide', function () { mn.open = false; R.style.overflow = ''; });   /* leaving by the logo: Back must not bring the menu back open */
  }

  D.addEventListener('click', function (e) {
    var b = e.target.closest('[data-mail]'); if (!b) return;
    var say = function (x) { var was = b.dataset.t || (b.dataset.t = b.textContent); b.textContent = x; clearTimeout(b._t); b._t = setTimeout(function () { b.textContent = was; }, 2200); };
    if (navigator.clipboard) navigator.clipboard.writeText('kangd4u@gmail.com').then(function () { say('copied'); }, function () { say('kangd4u@gmail.com'); }); else say('kangd4u@gmail.com');
    try { posthog.capture('email_copied'); } catch (x) {}
  });

  if (window.IntersectionObserver) {
    var mk = $('.mk'); if (mk && !calm) { mk.classList.add('wt'); var mo = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { mo.disconnect(); setTimeout(function () { mk.classList.remove('wt'); }, 450); } }, { rootMargin: '0px 0px -22% 0px' }); mo.observe(mk); }
    var io = new IntersectionObserver(function (es) { es.forEach(function (x) { var v = x.target; if (x.isIntersecting && !calm) { v.preload = 'auto'; var p = v.play(); if (p) p.catch(function () {}); } else v.pause(); }); }, { rootMargin: '10%' });
    D.querySelectorAll('video:not([controls]):not(.fm__v)').forEach(function (v) { io.observe(v); });
  }
})();

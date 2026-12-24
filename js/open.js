/* Opening, closing, gallery, email copy, video play. No layout depends on this file: without it the opening sits still and open. */
(function () {
  var D = document, R = D.documentElement, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, p) { return (p || D).querySelector(s); }, clamp = function (v) { return Math.max(0, Math.min(1, v)); };
  var ease = function (x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  function sb() { R.style.setProperty('--sb', innerWidth - R.clientWidth + 'px'); }

  /* opening: two lines part, the strip between them grows to the full screen, then runs sideways */
  var op = $('.op'), O = op && { st: $('.op__st'), a: $('.op__a'), b: $('.op__b'), s: $('.op__s'), r: $('.op__r'), hd: $('.hd') }, shut = 0;
  function size() {
    sb();
    if (O) {
      O.H = O.st.offsetHeight; O.h = O.hd.offsetHeight; O.la = O.a.offsetHeight + (O.a.offsetTop - O.h); O.lb = O.b.offsetHeight;
      O.s.style.top = O.h + 'px'; O.s.style.bottom = 0; O.over = Math.max(0, O.r.scrollWidth - R.clientWidth);
      O.first = O.H * .5; var big = Math.min(O.H - O.h - 24, 640); O.s.style.top = O.H - big + 'px'; O.s.style.bottom = 0; O.over = Math.max(0, O.r.scrollWidth - R.clientWidth); O.run = O.over * .7; op.style.height = calm ? '' : O.H + O.first + O.run + 'px';
    }
    if (C) { C.H = C.st.offsetHeight; C.h = O ? O.hd.offsetHeight : 64; C.la = C.a.offsetHeight; C.lb = C.b.offsetHeight; }
    draw();
  }
  /* closing: the same move backwards */
  var cl = $('.cl'), C = cl && { st: $('.cl__st'), a: $('.cl__a'), b: $('.cl__b'), s: $('.cl__s'), i: $('.cl__s img') };
  function draw() {
    var y = scrollY;
    if (O) {
      var p = calm ? 0 : clamp(y / O.first), e = p, end = Math.min(O.H - O.h - 24, 640), pad = (O.H - O.h - end) / 2, top = O.h + O.la + (pad - O.la) * e, bot = O.lb + (pad - O.lb) * e, gap = O.H - O.h - O.la - O.lb, half = shut * gap / 2;
      O.a.style.transform = 'translate3d(0,' + (half - (O.la + 20) * e) + 'px,0)'; O.b.style.transform = 'translate3d(0,' + (O.lb * e - half) + 'px,0)';
      O.s.style.top = top + 'px'; O.s.style.bottom = bot + 'px'; O.s.style.clipPath = shut ? 'inset(' + half + 'px 0)' : '';
      O.r.style.transform = calm ? '' : 'translate3d(' + -clamp((y - O.first * .35) / (O.run + O.first * .65)) * Math.max(0, O.r.scrollWidth - R.clientWidth) + 'px,0,0)';
    }
    if (C) {
      var q = calm ? .45 : clamp((y - cl.offsetTop) / (cl.offsetHeight - C.H) * 1.12), mid = C.h + (C.H - C.h - 88) / 2, open = Math.min(420, C.H - C.h - C.la - C.lb - 104), g = open * (1 - q), t = mid - (C.la + C.lb + g) / 2;
      C.a.style.top = t + 'px'; C.b.style.top = t + C.la + g + 'px'; C.s.style.top = t + C.la + 'px'; C.s.style.height = Math.max(0, g) + 'px';
      C.i.style.height = open + 'px'; C.i.style.top = '36%'; C.i.style.marginTop = -open * .36 + 'px';
    }
  }
  var due = 0; function tick() { if (!due) due = requestAnimationFrame(function () { due = 0; draw(); }); }
  if (O || C) {
    addEventListener('scroll', tick, { passive: true }); addEventListener('resize', size); size();
    if (D.fonts && D.fonts.ready) D.fonts.ready.then(size); addEventListener('load', size);
    if (O && calm) O.s.style.overflowX = 'auto';
    /* fresh landing: the line starts closed and parts by itself */
    var nav = (performance.getEntriesByType('navigation')[0] || {}).type, inside = false;
    try { inside = D.referrer && new URL(D.referrer).origin === location.origin; } catch (e) {}
    if (O && !calm && !location.hash && nav !== 'back_forward' && !inside && scrollY < 5) {
      shut = 1; draw(); R.classList.remove('wait');
      var t0 = 0; setTimeout(function () { requestAnimationFrame(function go(n) { t0 = t0 || n; var k = clamp((n - t0) / 1150); shut = 1 - ease(k); draw(); if (k < 1) requestAnimationFrame(go); }); }, 650);
    } else R.classList.remove('wait');
    if (O) O.r.addEventListener('focusin', function (e) {          /* keyboard: bring the focused piece on screen */
      if (calm) return; var a = e.target.closest('a'), x = a.offsetLeft / Math.max(1, O.r.scrollWidth - R.clientWidth);
      if (a.matches(':focus-visible')) { scrollTo(0, O.first * .35 + clamp(x - .03) * (O.run + O.first * .65)); O.s.scrollLeft = 0; }
    });
  }

  /* photos of daniel: click through */
  var gal = $('.gal');
  if (gal) gal.addEventListener('click', function () {
    var im = [].slice.call(gal.children), i = im.findIndex(function (x) { return x.classList.contains('on'); }), n = im[(i + 1) % im.length], after = im[(i + 2) % im.length];
    [n, after].forEach(function (x) { if (x.dataset.src) { x.src = x.dataset.src; x.removeAttribute('data-src'); } });
    im[i].classList.remove('on'); n.classList.add('on'); im[i].setAttribute('aria-hidden', 'true'); n.removeAttribute('aria-hidden');
    $('#gal-p').textContent = n.dataset.place; $('#gal-n').textContent = (i + 1) % im.length + 1 + ' / ' + im.length;
  });

  D.addEventListener('click', function (e) {
    var b = e.target.closest('[data-mail]'); if (!b) return;
    var say = function (x) { var was = b.dataset.t || (b.dataset.t = b.textContent); b.textContent = x; clearTimeout(b._t); b._t = setTimeout(function () { b.textContent = was; }, 2200); };
    if (navigator.clipboard) navigator.clipboard.writeText('kangd4u@gmail.com').then(function () { say('copied'); }, function () { say('kangd4u@gmail.com'); }); else say('kangd4u@gmail.com');
    try { posthog.capture('email_copied'); } catch (x) {}
  });

  if (window.IntersectionObserver) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (x) { var v = x.target; if (x.isIntersecting && !calm) { v.preload = 'auto'; var p = v.play(); if (p) p.catch(function () {}); } else v.pause(); }); }, { rootMargin: '10%' });
    D.querySelectorAll('video').forEach(function (v) { io.observe(v); });
  }
})();

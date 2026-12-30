/* Opening, closing, gallery, swipe dots, phone menu, email copy, video play. No layout depends on this file: without it the opening sits still and open. */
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
    var fresh = !calm && !location.hash && nav !== 'back_forward' && !inside && scrollY < 5;
    if (fresh && !phone.matches && O.st.animate) opening();
    else if (fresh) {
      shut = 1; draw(); R.classList.remove('wait');
      var t0 = 0, part = function () { sb(); setTimeout(function () { requestAnimationFrame(function go(n) { t0 = t0 || n; var k = clamp((n - t0) / 1150); shut = 1 - ease(k); draw(); if (k < 1) requestAnimationFrame(go); }); }, 650); };
      if (R.classList.contains('film')) addEventListener('filmend', function () { size(); part(); }, { once: true }); else part();   /* the film plays first */
    } else R.classList.remove('wait');
    O.r.addEventListener('focusin', function (e) {          /* keyboard: bring the focused piece on screen */
      if (calm || still) return; var a = e.target.closest('a'), x = a.offsetLeft / Math.max(1, O.r.scrollWidth - R.clientWidth);
      if (a.matches(':focus-visible')) { scrollTo(0, O.first * .35 + clamp(x - .03) * (O.run + O.first * .65)); O.s.scrollLeft = 0; }
    });
  } else sb();

  /* desktop opening, over the page: the line starts closed, parts around the work, then closes into the headline. Any scroll, click or key skips it. */
  function opening() {
    var ov = D.createElement('div'), st = O.st.cloneNode(true), q = function (s) { return $(s, st); }, over = 0, evs = ['wheel', 'touchstart', 'pointerdown', 'keydown', 'resize'];
    ov.className = 'ov'; ov.setAttribute('aria-hidden', 'true'); ov.innerHTML = '<div class="ov__bg"></div>'; ov.appendChild(st);
    $('h1', st).remove(); q('.op__r').classList.remove('sw'); st.querySelectorAll('a').forEach(function (a) { a.tabIndex = -1; });
    D.body.appendChild(ov); R.classList.add('opn'); R.classList.remove('wait');
    var a = q('.op__a'), b = q('.op__b .d'), n = q('.op__n'), s = q('.op__s'), bg = $('.ov__bg', ov), k = Math.ceil(s.offsetHeight / 2) + 1;
    var mv = function (x, y) { return 'translate3d(' + x + 'px,' + y + 'px,0)'; }, wait = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };
    var go = function (el, f, ms, o) { return el.animate(f, Object.assign({ duration: ms, easing: 'cubic-bezier(.65,0,.35,1)', fill: 'both' }, o)).finished; };
    var end = function () { if (over) return; over = 1; evs.forEach(function (e) { removeEventListener(e, skip); }); R.classList.remove('opn'); ov.remove(); };
    var skip = function () { if (over) return; over = 1; evs.forEach(function (e) { removeEventListener(e, skip); }); R.classList.remove('opn'); ov.style.pointerEvents = 'none'; go(ov, [{ opacity: 1 }, { opacity: 0 }], 200).then(function () { ov.remove(); }); };
    evs.forEach(function (e) { addEventListener(e, skip, { passive: true }); });
    a.style.transform = mv(0, k); b.style.transform = n.style.transform = mv(0, -k); s.style.clipPath = 'inset(' + k + 'px 0)';
    var seen = new Promise(function (r) { if (!D.hidden) return r(); D.addEventListener('visibilitychange', function f() { if (!D.hidden) { D.removeEventListener('visibilitychange', f); r(); } }); });
    var pics = Promise.all([].slice.call(s.querySelectorAll('img'), 0, 2).map(function (i) { return i.decode().catch(function () {}); }));
    seen.then(function () { return Promise.all([wait(650), Promise.race([pics, wait(1500)])]); }).then(function () {
      if (over) return; [b, n].forEach(function (x) { go(x, [{ transform: mv(0, -k) }, { transform: mv(0, 0) }], 1150); }); go(s, [{ clipPath: 'inset(' + k + 'px 0)' }, { clipPath: 'inset(0px 0)' }], 1150);
      return go(a, [{ transform: mv(0, k) }, { transform: mv(0, 0) }], 1150);
    }).then(function () { return wait(450); }).then(function () {
      if (over) return;
      var to = function (x, y) { var p = $('.l', x).getBoundingClientRect(), t = $('.l', y).getBoundingClientRect(); return mv(t.left - p.left, t.top - p.top); }, ta = to(a, O.a), tb = to(b, $('.d', O.b)), h = s.offsetHeight, top = s.getBoundingClientRect().top, mid = $('.d', O.b).getBoundingClientRect().top - top;
      go(n, [{ opacity: 1 }, { opacity: 0 }], 250); go(s, [{ clipPath: 'inset(0px 0)' }, { clipPath: 'inset(' + clamp(mid / h) * h + 'px 0 ' + (1 - clamp(mid / h)) * h + 'px)' }], 800); go(s, [{ opacity: 1 }, { opacity: 0 }], 250, { delay: 480, easing: 'linear' });
      go(bg, [{ opacity: 1 }, { opacity: 0 }], 550, { delay: 500, easing: 'ease' }); go(b, [{ transform: mv(0, 0) }, { transform: tb }], 950); return go(a, [{ transform: mv(0, 0) }, { transform: ta }], 950).then(function () { return wait(120); });
    }).then(end, end);
  }

  /* closing, desktop: two lines meet as the photo between them shuts. Phone: still. */
  var cl = $('.cl'), C = cl && { st: $('.cl__st'), a: $('.cl__a'), b: $('.cl__b'), s: $('.cl__s'), i: $('.cl__s img') };
  function csize() { if (still) { [C.a, C.b, C.s, C.i].forEach(function (x) { x.style.cssText = ''; }); return; } C.H = C.st.offsetHeight; C.h = $('.hd').offsetHeight; C.la = C.a.offsetHeight; C.lb = C.b.offsetHeight; cdraw(); }
  function cdraw() {
    if (still) return;
    var q = calm ? .45 : clamp((scrollY - cl.offsetTop) / (cl.offsetHeight - C.H) * 1.12), mid = C.h + (C.H - C.h - 88) / 2, open = Math.min(420, C.H - C.h - C.la - C.lb - 104), g = open * (1 - q), t = mid - (C.la + C.lb + g) / 2;
    C.a.style.top = t + 'px'; C.b.style.top = t + C.la + g + 'px'; C.s.style.top = t + C.la + 'px'; C.s.style.height = Math.max(0, g) + 'px';
    C.i.style.height = open + 'px'; C.i.style.top = '36%'; C.i.style.marginTop = -open * .36 + 'px';
  }
  if (C) { var cd = 0; addEventListener('scroll', function () { if (!cd) cd = requestAnimationFrame(function () { cd = 0; cdraw(); }); }, { passive: true }); addEventListener('resize', csize); csize(); if (D.fonts && D.fonts.ready) D.fonts.ready.then(csize); addEventListener('load', csize); }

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

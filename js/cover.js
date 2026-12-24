/* Home cover (2026-12-23): the first screen is only the header and the headline. A click, swipe, scroll or key parts it along
   the gap between the two lines and shows About underneath; from there the page scrolls normally. The name in the header closes
   it again. The head snippet adds html.dk-cover on a fresh landing only (not on a #link, Back, or a visit from another page). */
(function () {
  var root = document.documentElement, cv = document.getElementById('cover');
  if (!cv) return;
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var btn = cv.querySelector('.cv__go'), main = document.getElementById('main'), foot = document.querySelector('footer');
  var p = 0, raf = 0, busy = false, drag = null, peek = 0, touched = false, wheelAt = 0;

  function set(v) { p = Math.max(0, Math.min(1, v)); root.style.setProperty('--cv', p.toFixed(4)); }
  function covered() { return root.classList.contains('dk-cover'); }
  function lock(on) { main.inert = on; if (foot) foot.inert = on; }
  function ease(x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
  function out(x) { return 1 - Math.pow(1 - x, 4); }
  function tween(to, ms, fn, done) {
    cancelAnimationFrame(raf);
    var from = p, t0 = 0;
    raf = requestAnimationFrame(function step(now) {
      if (!t0) t0 = now;
      var k = Math.min(1, (now - t0) / ms);
      set(from + (to - from) * fn(k));
      if (k < 1) raf = requestAnimationFrame(step); else if (done) done();
    });
  }
  function open(then) {
    if (busy || !covered()) return;
    busy = true; clearTimeout(peek); cv.classList.add('is-going');
    try { if (window.posthog && posthog.capture) posthog.capture('home_cover_opened'); } catch (e) {}
    var had = document.activeElement === btn;
    function done() {
      set(1); lock(false);
      /* a trackpad keeps coasting after the swipe: hold the page until that stops, so About does not fly past */
      (function settle() {
        if (performance.now() - wheelAt < 110 && performance.now() - opened < 900) return setTimeout(settle, 60);
        root.classList.remove('dk-cover'); cv.classList.remove('is-going'); busy = false;
        if (had) { var h = document.getElementById('ey-h'); h.tabIndex = -1; h.focus({ preventScroll: true }); }
        if (then) then();
      })();
    }
    var opened = 0;
    if (calm) { cv.style.opacity = 0; setTimeout(function () { opened = performance.now(); done(); cv.style.opacity = ''; }, 220); return; }
    tween(1, p > .02 ? 620 + 380 * (1 - p) : 1100, p > .02 ? out : ease, function () { opened = performance.now(); done(); });
  }
  function close() {
    if (busy || covered()) return;
    busy = true; set(1); root.classList.add('dk-cover'); cv.classList.add('is-going'); lock(true);
    function done() {
      set(0); cv.classList.remove('is-going'); busy = false;
      if (window.__lenis) window.__lenis.scrollTo(0, { immediate: true, force: true });
      scrollTo(0, 0); btn.focus({ preventScroll: true });
    }
    if (calm) done(); else tween(0, 900, ease, done);
  }

  /* click, or drag any direction: the halves follow the finger and finish on their own */
  cv.addEventListener('pointerdown', function (e) {
    if (busy || e.button) return;
    touched = true; clearTimeout(peek); cancelAnimationFrame(raf);
    drag = { x: e.clientX, y: e.clientY, p: p, t: performance.now(), far: 0 };
    try { cv.setPointerCapture(e.pointerId); } catch (x) {}
  });
  cv.addEventListener('pointermove', function (e) {
    if (!drag) return;
    drag.far = Math.max(Math.abs(e.clientX - drag.x), Math.abs(e.clientY - drag.y));
    if (!calm && drag.far > 6) set(drag.p + (drag.far - 6) / (innerHeight * .75));
  });
  cv.addEventListener('pointerup', function () {
    if (!drag) return;
    var d = drag, fast = d.far / Math.max(1, performance.now() - d.t) > .35; drag = null;
    if (d.far < 8 || d.far > innerHeight * .14 || (fast && d.far > 24)) open(); else tween(0, 420, out);
  });
  cv.addEventListener('pointercancel', function () { if (drag) { drag = null; tween(0, 420, out); } });
  btn.addEventListener('click', function (e) { if (!e.detail) open(); });      /* keyboard and screen readers */
  addEventListener('wheel', function (e) {
    if (!covered()) return;
    e.preventDefault(); wheelAt = performance.now();
    if (!document.querySelector('dialog[open]') && !document.body.classList.contains('no-scroll') && Math.abs(e.deltaY) + Math.abs(e.deltaX) > 3) open();
  }, { passive: false });
  addEventListener('keydown', function (e) {
    if (!covered() || document.body.classList.contains('no-scroll') || e.metaKey || e.ctrlKey || e.altKey) return;
    if (/^(ArrowDown|ArrowRight|PageDown|End|Escape)$/.test(e.key) || ((e.key === ' ' || e.key === 'Enter') && e.target === document.body)) { e.preventDefault(); open(); }
  });
  addEventListener('scroll', function () { if (covered() && !busy && scrollY) scrollTo(0, 0); });   /* the page waits underneath */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a');
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    if (a.matches('.hd__logo')) { e.preventDefault(); close(); }
    else if (covered() && /^#./.test(a.getAttribute('href') || '')) { e.preventDefault(); setTimeout(function () { open(function () { a.click(); }); }, 0); }
  }, true);

  if (!covered()) { set(1); return; }
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  scrollTo(0, 0); set(0); lock(true);
  /* one small peek, so it reads as something that opens */
  if (!calm) peek = setTimeout(function () {
    if (touched || busy) return;
    tween(.045, 620, ease, function () { if (!touched && !busy) tween(0, 720, ease); });
  }, 3500);
})();

/* the marker on "pay attention." */
(function () {
  var m = document.querySelector('.pv-inter__m');
  if (!m || !window.IntersectionObserver || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  m.classList.add('is-wait');
  var io = new IntersectionObserver(function (es) {
    if (es[0].isIntersecting) { io.disconnect(); setTimeout(function () { m.classList.remove('is-wait'); }, 450); }
  }, { rootMargin: '0px 0px -22% 0px' });
  io.observe(m);
})();

/* fine print: the light trails the cursor slightly (css/home.css) */
(function(){
  var f=document.querySelector('.fp');if(!f)return;
  var calm=matchMedia('(prefers-reduced-motion:reduce)').matches,x=0,y=0,tx=0,ty=0,raf=0;
  f.classList.add('is-lit');
  function put(){f.style.setProperty('--fx',x.toFixed(1)+'px');f.style.setProperty('--fy',y.toFixed(1)+'px')}
  function step(){x+=(tx-x)*.2;y+=(ty-y)*.2;put();raf=Math.abs(tx-x)+Math.abs(ty-y)>.3?requestAnimationFrame(step):0}
  function aim(e){var b=f.getBoundingClientRect();tx=e.clientX-b.left;ty=e.clientY-b.top}
  f.addEventListener('pointerenter',function(e){if(e.pointerType!=='mouse')return;aim(e);x=tx;y=ty;put();f.classList.add('is-on')});
  f.addEventListener('pointermove',function(e){if(e.pointerType!=='mouse')return;aim(e);if(calm){x=tx;y=ty;put()}else if(!raf)raf=requestAnimationFrame(step)});
  f.addEventListener('pointerleave',function(){f.classList.remove('is-on')});
})();

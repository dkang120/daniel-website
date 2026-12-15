/* Desktop layer: screen rail, reveal-on-arrival, home header state, Beyond click-to-advance.
   Runs only at ≥1008px. */
(function () {
  if (!window.matchMedia('(min-width: 1008px)').matches) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var body = document.body, HH = 60;
  var screens = [].slice.call(document.querySelectorAll('[data-dscr]'));
  function go(el) { if (el) el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); }

  function q(root, sel) { return [].slice.call(root.querySelectorAll(sel)); }
  function targets(s) {
    var c = s.classList;
    if (c.contains('hero')) return [];
    if (c.contains('editorial__text') || c.contains('editorial__figure')) return [].slice.call(s.children);
    if (c.contains('work')) return q(s, '.card');
    if (c.contains('pdp')) return q(s, '.pdp__head > *, .pdp__meta, .accs, .story, .star__sec, .star__glance, .lt__r, .pdp__body > .btn');
    if (c.contains('exp-overview')) return q(document, '.care__side > *').concat(q(s, 'tr'));
    if (c.contains('exp-group')) return q(s, '.exp-group__label, .exp');
    if (c.contains('gal__item')) { var out = q(s, 'img, .gal__text'), n = s.nextElementSibling; while (n && !n.hasAttribute('data-dscr')) { out = out.concat(q(n, '.gal__intro > *, img, .gal__text')); n = n.nextElementSibling; } return out; }
    if (c.contains('care') && s.querySelector('.exp-overview')) return q(s, '.care__side > *, .exp-overview tr');
    if (c.contains('care') && s.querySelector('.vals')) return q(s, '.vals li');
    if (c.contains('skills')) return q(s, '.care__side > *, .skills__grp, .skills__src');
    if (c.contains('care')) return q(s, '.care__side > *, .care__main > p, .field, .btn');
    if (c.contains('rec')) return q(s, '.centered');
    if (c.contains('footer')) return q(s, '.footer__next, .footer__inner, .footer__copy');
    return [];
  }
  screens.forEach(function (s) {
    var list = targets(s);
    list.forEach(function (el, i) { el.classList.add('rv'); el.style.setProperty('--i', Math.min(i, 10)); });
    s._rv = list;
  });

  var dots = [];
  if (screens.length > 1) {
    var rail = document.createElement('nav'); rail.className = 'rail'; rail.setAttribute('aria-label', 'Screens');
    screens.forEach(function (s, i) {
      var b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', 'Go to screen ' + (i + 1));
      b.addEventListener('click', function () { go(s); });
      rail.appendChild(b); dots.push(b);
    });
    body.appendChild(rail);
  }
  var current = -1;
  function track() {
    var best = 0, bd = Infinity;
    screens.forEach(function (s, k) { var d = Math.abs(s.getBoundingClientRect().top - HH); if (d < bd) { bd = d; best = k; } });
    if (best === current) return; current = best;
    dots.forEach(function (d, k) { d.setAttribute('aria-current', k === best ? 'true' : 'false'); });
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting && (e.intersectionRatio >= 0.3 || e.intersectionRect.height >= window.innerHeight * 0.3) && !(e.target.classList.contains('work') && !window.__wscr)) (e.target._rv || []).forEach(function (el) { el.classList.add('in'); }); });
    track();
  }, { threshold: [0, 0.3, 0.6, 1] });
  screens.forEach(function (s) { io.observe(s); });
  /* Work: projects stay hidden until the first scroll (a handwritten nudge points down), then reveal in sequence */
  var wk = document.querySelector('main.work[data-dscr]');
  function wkShow() { window.__wscr = true; (wk._rv || []).forEach(function (el) { el.classList.add('in'); }); }
  /* arriving mid-page (back button, link to a project) shows the projects straight away */
  if (wk && (window.scrollY > 8 || location.hash)) wkShow();
  if (wk) window.addEventListener('pageshow', function () { if (window.scrollY > 8) wkShow(); });
  if (wk) window.addEventListener('scroll', function once() { if (window.scrollY < 8) return; window.__wscr = true; (wk._rv || []).forEach(function (el) { el.classList.add('in'); }); window.removeEventListener('scroll', once); }, { passive: true });
  var ticking = false;
  window.addEventListener('scroll', function () { if (ticking) return; ticking = true; requestAnimationFrame(function () { ticking = false; track(); }); }, { passive: true }); track();

  /* case pages: if the details would run past the screen, start with accordions collapsed */
  var pdp = document.querySelector('.pdp[data-dscr]');
  if (pdp && pdp.scrollHeight > window.innerHeight - HH + 2) [].forEach.call(pdp.querySelectorAll('.acc:not(.acc--keep)'), function (d) { d.open = false; });

  /* scrolling is native (no wheel hijack): trackpad momentum and scrolling up both behave normally */

  var hero = document.querySelector('.hero');
  if (hero) {
    var past = function () { body.classList.toggle('d-past', hero.getBoundingClientRect().bottom <= HH + 1); };
    window.addEventListener('scroll', past, { passive: true }); past();
  }

  [].forEach.call(document.querySelectorAll('.gal__item img'), function (img) {
    img.addEventListener('click', function () {
      var row = img.closest('.gal__item'); while (row && !row.hasAttribute('data-dscr')) row = row.previousElementSibling;
      go(screens[screens.indexOf(row) + 1]);
    });
  });
})();

/* Work index: hover a project name to float its image under the cursor; click to glide to the full case */
(function () {
  var idx = document.querySelector('.widx'), pv = document.querySelector('.widx-pv');
  if (!idx || !pv || !window.matchMedia('(min-width: 1008px) and (hover: hover)').matches) return;
  var img = pv.querySelector('img'), x = 0, y = 0, cx = 0, cy = 0, raf = null, reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function loop() { cx += (x - cx) * (reduce ? 1 : 0.14); cy += (y - cy) * (reduce ? 1 : 0.14); pv.style.transform = 'translate(' + cx + 'px,' + cy + 'px)'; raf = Math.abs(x - cx) + Math.abs(y - cy) > 0.5 ? requestAnimationFrame(loop) : null; }
  idx.addEventListener('mousemove', function (e) { x = e.clientX + 40; y = e.clientY - 250; if (!raf) raf = requestAnimationFrame(loop); });
  idx.querySelectorAll('a').forEach(function (a) {
    a.addEventListener('mouseenter', function (e) { img.src = a.getAttribute('data-pv'); if (!pv.classList.contains('on')) { cx = x = e.clientX + 40; cy = y = e.clientY - 250; } pv.classList.add('on'); idx.classList.add('is-hover'); a.classList.add('is-on'); });
    a.addEventListener('mouseleave', function () { pv.classList.remove('on'); idx.classList.remove('is-hover'); a.classList.remove('is-on'); });
    a.addEventListener('click', function (e) { var t = document.querySelector(a.getAttribute('href')); if (!t) return; e.preventDefault(); t.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' }); });
  });
})();

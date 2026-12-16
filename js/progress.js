/* Small mono label that follows the mouse over tiles with data-tip (2026-12-16), after itseileenyang.com.
   Used where a tile does not open a case page: "in progress" (not a link; a tap shows it on touch) and "visit site" (opens the live site). */
(function () {
  var els = document.querySelectorAll('[data-tip]');
  if (!els.length) return;
  var lb = document.createElement('span'), t = 0;
  lb.className = 'ipl'; lb.setAttribute('aria-hidden', 'true');
  document.body.append(lb);
  function at(e) {
    var x = Math.min(e.clientX + 16, innerWidth - lb.offsetWidth - 8), y = Math.max(e.clientY - 34, 8);
    lb.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
  }
  function hide() { lb.classList.remove('is-on'); }
  [].forEach.call(els, function (el) {
    var tip = el.getAttribute('data-tip'), link = el.tagName === 'A';
    el.addEventListener('pointermove', function (e) {
      if (e.pointerType === 'touch') return;
      var on = !!e.target.closest('.proj__media'); if (on) { lb.textContent = tip; at(e); } lb.classList.toggle('is-on', on);
    }, { passive: true });
    el.addEventListener('pointerleave', function (e) { if (e.pointerType !== 'touch') hide(); });
    if (link) { el.addEventListener('click', hide); return; }
    el.addEventListener('click', function (e) {
      lb.textContent = tip; at(e); lb.classList.add('is-on', 'is-hit');
      clearTimeout(t); t = setTimeout(function () { lb.classList.remove('is-hit'); if (matchMedia('(hover: none)').matches) hide(); }, matchMedia('(hover: none)').matches ? 1600 : 180);
      try { if (window.posthog && posthog.capture) posthog.capture('in_progress_click', { project: 'mai-mai' }); } catch (_) {}
    });
  });
  addEventListener('scroll', hide, { passive: true });
})();

/* Looping tile videos (Mai Mai): play only while on screen, stay on the poster with reduced motion */
(function () {
  var vids = document.querySelectorAll('video[data-loop]');
  if (!vids.length || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { var p = e.target.play(); if (p && p.catch) p.catch(function () {}); } else e.target.pause(); });
  }, { rootMargin: '100px 0px' });
  [].forEach.call(vids, function (v) { v.muted = true; io.observe(v); });
})();

/* Fitness 19 bars grow once when they scroll into view */
(function () {
  var brs = document.querySelectorAll('.rr__m--bars .br');
  if (!brs.length || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  [].forEach.call(brs, function (b) { b.classList.add('br--wait'); });
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { [].forEach.call(brs, function (b) { b.classList.remove('br--wait'); }); io.disconnect(); } });
  }, { threshold: 0.4 });
  io.observe(brs[0].parentNode);
})();

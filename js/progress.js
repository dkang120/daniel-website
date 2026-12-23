/* "in progress" over the Mai Mai tiles (2026-12-16), after itseileenyang.com: the word takes the pointer's place,
   springs in as a small label, and stays correct while the page scrolls under a still mouse. A tap shows it on touch. */
(function () {
  var els = document.querySelectorAll('[data-tip]');
  if (!els.length) return;
  var lb = document.createElement('div'), tx = document.createElement('span'), t = 0, x = -1, y = -1, raf = 0;
  lb.className = 'ipl'; lb.setAttribute('aria-hidden', 'true'); lb.appendChild(tx);
  document.body.append(lb);
  function at(px, py) { lb.style.transform = 'translate3d(' + px + 'px,' + py + 'px,0)'; }
  function over(n) {
    var m = n && n.closest ? n.closest('[data-tip] .proj__media') : null;
    if (m) tx.textContent = m.closest('[data-tip]').getAttribute('data-tip');
    lb.classList.toggle('is-on', !!m);
  }
  addEventListener('pointermove', function (e) {
    if (e.pointerType === 'touch') return;
    x = e.clientX; y = e.clientY; at(x, y); over(e.target);
  }, { passive: true });
  addEventListener('scroll', function () {
    if (x < 0) { lb.classList.remove('is-on'); return; }
    if (!raf) raf = requestAnimationFrame(function () { raf = 0; over(document.elementFromPoint(x, y)); });
  }, { passive: true });
  document.documentElement.addEventListener('pointerleave', function () { x = -1; lb.classList.remove('is-on'); });
  [].forEach.call(els, function (el) {
    el.addEventListener('click', function (e) {
      var touch = matchMedia('(hover: none)').matches;
      if (touch) { tx.textContent = el.getAttribute('data-tip'); at(e.clientX, Math.max(e.clientY - 34, 16)); lb.classList.add('is-on'); }
      else lb.classList.add('is-hit');
      clearTimeout(t); t = setTimeout(function () { lb.classList.remove('is-hit'); if (touch) lb.classList.remove('is-on'); }, touch ? 1600 : 140);
      try { if (window.posthog && posthog.capture) posthog.capture('in_progress_click', { project: 'mai-mai' }); } catch (_) {}
    });
  });
})();

/* Looping tile videos (Mai Mai): play only while on screen, stay on the poster with reduced motion */
(function () {
  var vids = document.querySelectorAll('video[data-loop]');
  if (!vids.length || document.querySelector('script[src*="calm.js"]') || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { var p = e.target.play(); if (p && p.catch) p.catch(function () {}); } else e.target.pause(); });
  }, { rootMargin: '100px 0px' });
  [].forEach.call(vids, function (v) { v.muted = true; io.observe(v); });
})();

/* Tile clips that tell a story (ModelLab text buddy): start from the first frame once the tile is mostly on screen,
   and rewind when it has left, so every visit sees it from the beginning (2026-12-23). Reduced motion shows a finished still. */
(function () {
  var vids = document.querySelectorAll('video[data-enter]');
  if (!vids.length) return;
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    [].forEach.call(vids, function (v) { if (v.dataset.still) v.poster = v.dataset.still; }); return;
  }
  var near = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting && scrollY > 10) { e.target.preload = 'auto'; near.unobserve(e.target); } });
  }, { rootMargin: '0px 0px 100% 0px', threshold: [0, .01] });
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      var v = e.target;
      if (e.intersectionRatio >= .6) { if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } }
      else if (!e.isIntersecting) { v.pause(); if (v.currentTime) v.currentTime = 0; }
    });
  }, { threshold: [0, .6] });
  [].forEach.call(vids, function (v) { v.muted = true; near.observe(v); io.observe(v); });
})();

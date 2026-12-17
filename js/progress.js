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
  if (!vids.length || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { var p = e.target.play(); if (p && p.catch) p.catch(function () {}); } else e.target.pause(); });
  }, { rootMargin: '100px 0px' });
  [].forEach.call(vids, function (v) { v.muted = true; io.observe(v); });
})();

/* JC in Me tile: every few seconds the template moves to the next post and the feed lights the same one (2026-12-16).
   Runs only while the tile is on screen and the tab is visible; stays on the first post with reduced motion. */
(function () {
  var tpl = document.querySelector('[data-tpl]');
  if (!tpl || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var ps = [].slice.call(tpl.querySelectorAll('.tpl__p')), box = tpl.querySelector('.tpl__box'),
      feed = [].slice.call(document.querySelectorAll('#p-jc .feed img')), k = 0, timer = 0, busy = false, seen = false;
  function guide(p) { box.style.setProperty('--b', p.style.getPropertyValue('--b')); }
  guide(ps[0]);
  function step() {
    var a = ps[k], b = ps[k = (k + 1) % ps.length]; busy = true;
    a.classList.remove('is-txt');
    setTimeout(function () {
      a.classList.add('is-under'); a.classList.remove('is-on'); b.classList.add('is-on'); guide(b);
      feed.forEach(function (m) { m.classList.toggle('is-lit', m.dataset.n === b.dataset.n); });
    }, 400);
    setTimeout(function () { b.classList.add('is-txt'); }, 1200);
    setTimeout(function () { a.classList.remove('is-under'); busy = false; }, 1650);
  }
  function set() {
    var go = seen && !document.hidden;
    if (go && !timer) timer = setInterval(function () { if (!busy) step(); }, 4600);
    if (!go && timer) { clearInterval(timer); timer = 0; }
  }
  new IntersectionObserver(function (es) { seen = es[es.length - 1].isIntersecting; set(); }, { threshold: 0.35 }).observe(tpl);
  document.addEventListener('visibilitychange', set);
})();

/* TMU tile: every few seconds the three prints trade places, so each post gets a turn in front (2026-12-17).
   Runs only while the tile is on screen and the tab is visible; stays still with reduced motion. */
(function () {
  var box = document.querySelector('.prints');
  if (!box || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var timer = 0, busy = false, seen = false;
  function at(s) { return box.querySelector('.print--' + s); }
  function step() {
    var l = at('l'), c = at('c'), r = at('r'); busy = true;
    box.classList.add('is-shift');
    c.className = 'print print--l'; l.className = 'print print--r'; r.className = 'print print--c';
    setTimeout(function () { box.classList.remove('is-shift'); busy = false; }, 820);
  }
  function set() {
    var go = seen && !document.hidden;
    if (go && !timer) timer = setInterval(function () { if (!busy) step(); }, 3400);
    if (!go && timer) { clearInterval(timer); timer = 0; }
  }
  new IntersectionObserver(function (es) { seen = es[es.length - 1].isIntersecting; set(); }, { threshold: 0.35 }).observe(box);
  document.addEventListener('visibilitychange', set);
})();

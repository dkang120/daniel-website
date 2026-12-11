/* Matcha cursor — modeled on itseileenyang.com's cursor (measured from her build):
   12px white square on the pointer (difference blend), a 30px pixel-art sprite trailing on a
   spring (stiffness 170, damping 20, mass 0.7) offset 14/10px, sprite swaps to the heart
   version + scales 1.1 over project cards, 0.85 on press, a mono label replaces the square
   over [data-cursor-label], native I-beam over selectable text.
   Desktop pointers only; off with reduced motion.
   2026-12-11: the normal arrow stays visible (the custom cursor got in the way); the bowl is a small buddy trailing beside it, no square, no label. */
(function () {
  var MQ = '(pointer: fine) and (prefers-reduced-motion: no-preference)';
  if (!window.matchMedia || !matchMedia(MQ).matches) return;
  var root = document.documentElement;
  var base = (document.currentScript && document.currentScript.src || '').replace(/js\/cursor\.js.*$/, '');
  var SRC = base + 'images/cursor/matcha.png', SRC_H = base + 'images/cursor/matcha-heart.png';
  new Image().src = SRC_H;

  [].forEach.call(document.querySelectorAll('.proj__a'), function (a) {
    if (!a.hasAttribute('data-cursor-label')) a.setAttribute('data-cursor-label', 'view case');
    a.classList.add('project-card');
  });

  function el(cls, tag) { var e = document.createElement(tag || 'div'); e.className = cls; e.setAttribute('aria-hidden', 'true'); return e; }
  var spW = el('mc-sp'), sp = el('mc-sp__img', 'img');
  sp.src = SRC; sp.alt = ''; sp.draggable = false; spW.appendChild(sp);
  var sqW = el('mc-dot'), sq = el('mc-dot__sq'); sqW.appendChild(sq);
  var lbW = el('mc-dot'), lb = el('mc-lbl', 'span'); lbW.appendChild(lb);
  document.body.append(spW);
  root.classList.add('custom-cursor');

  var x = -100, y = -100, sx = -100, sy = -100, vx = 0, vy = 0, last = 0, raf = 0;
  var K = 170, D = 20, M = 0.7;
  function step(t) {
    var dt = Math.min(0.032, last ? (t - last) / 1000 : 0.016); last = t;
    for (var i = 0; i < 2; i++) { var h = dt / 2;
      vx += ((-K * (sx - x) - D * vx) / M) * h; sx += vx * h;
      vy += ((-K * (sy - y) - D * vy) / M) * h; sy += vy * h; }
    spW.style.transform = 'translate3d(' + sx + 'px,' + sy + 'px,0)';
    if (Math.abs(sx - x) + Math.abs(sy - y) + Math.abs(vx) + Math.abs(vy) > 0.05) raf = requestAnimationFrame(step);
    else { sx = x; sy = y; raf = 0; last = 0; spW.style.transform = 'translate3d(' + sx + 'px,' + sy + 'px,0)'; }
  }

  var vis = false, grow = false, label = null, text = false, down = false;
  function paint() {
    root.classList.toggle('mc-vis', vis); root.classList.toggle('mc-grow', grow);
    root.classList.toggle('mc-down', down); root.classList.toggle('mc-lbl-on', !!label);
    root.classList.toggle('mc-txt', text); root.classList.toggle('cursor-text', text);
    var want = grow ? SRC_H : SRC; if (sp.getAttribute('src') !== want) sp.src = want;
  }
  var SKIP = 'a, button, [role="button"], input, textarea, select, label, summary, [data-cursor-label], [data-cursor="grow"], .project-card';
  function overText(cx, cy) {
    var n = null, o = 0;
    if (document.caretPositionFromPoint) { var p = document.caretPositionFromPoint(cx, cy); if (p) { n = p.offsetNode; o = p.offset; } }
    else if (document.caretRangeFromPoint) { var r = document.caretRangeFromPoint(cx, cy); if (r) { n = r.startContainer; o = r.startOffset; } }
    if (!n || n.nodeType !== 3) return false;
    var s = n.textContent || ''; if (!s.trim()) return false;
    var pe = n.parentElement; if (!pe || pe.closest(SKIP) || getComputedStyle(pe).userSelect === 'none') return false;
    var rg = document.createRange();
    function hit(i) { if (i < 0 || i >= s.length) return false; rg.setStart(n, i); rg.setEnd(n, i + 1);
      var rs = rg.getClientRects(); for (var k = 0; k < rs.length; k++) { var q = rs[k];
        if (cx >= q.left - 1 && cx <= q.right + 1 && cy >= q.top && cy <= q.bottom) return true; } return false; }
    return hit(o) || hit(o - 1);
  }
  addEventListener('pointermove', function (e) {
    if (e.pointerType && e.pointerType !== 'mouse' && e.pointerType !== 'pen') return;
    x = e.clientX; y = e.clientY;
    sqW.style.transform = lbW.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
    if (!vis) { vis = true; if (sx < -50) { sx = x; sy = y; } }
    var t = e.target && e.target.closest ? e.target : null;
    grow = !!(t && t.closest('.project-card, [data-cursor="grow"]'));
    var lEl = t && t.closest('[data-cursor-label]'); var l = lEl ? lEl.getAttribute('data-cursor-label') : null;
    if (l !== label) { label = l; if (l) lb.textContent = l; }
    text = false;
    paint(); if (!raf) raf = requestAnimationFrame(step);
  }, { passive: true });
  addEventListener('pointerdown', function (e) { if (e.button === 0) { down = true; paint(); } }, { passive: true });
  function up() { down = false; paint(); }
  addEventListener('pointerup', up, { passive: true }); addEventListener('pointercancel', up, { passive: true }); addEventListener('blur', up);
  root.addEventListener('pointerleave', function () { vis = false; paint(); });
})();

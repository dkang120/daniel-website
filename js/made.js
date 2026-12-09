/* "How I made it" row (css/made.css): smooth open/close, drafts strip arrows + drag, the call (tap one,
   both verdicts show), and the buddy's real welcome texts typing in. PostHog gets an event on open and on pick
   so Daniel can see whether people use it. Reduced motion: everything is instant. */
(function () {
  var root = document.querySelector('[data-mk]');
  if (!root) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var EASE = 'cubic-bezier(.22,1,.36,1)';
  function track(ev, props) { try { if (window.posthog && posthog.capture) posthog.capture(ev, props || {}); } catch (e) {} }
  var page = root.getAttribute('data-mk') || 'case';

  /* 1. open / close with a height animation (native <details> underneath, so it works without JS) */
  var det = root.querySelector('details'), sum = det.querySelector('summary'), body = det.querySelector('.mk__body');
  var anim = null, opened = false, want = det.open;
  function first() { if (!opened) { opened = true; track('made_open', { case: page }); } }
  sum.addEventListener('click', function (e) {
    if (reduce || !body.animate) { if (!det.open) first(); return; }
    e.preventDefault();
    want = !want;
    var from = det.open ? body.offsetHeight : 0;
    if (anim) { anim.cancel(); anim = null; }
    if (want) { det.open = true; first(); }
    var to = want ? body.scrollHeight : 0;
    var a = anim = body.animate([{ height: from + 'px' }, { height: to + 'px' }], { duration: want ? 560 : 380, easing: EASE });
    a.onfinish = function () { if (anim === a) anim = null; if (!want) det.open = false; };
  });

  /* 2. drafts strip: arrows, counter, mouse drag (touch and trackpads scroll natively) */
  var strip = root.querySelector('.mk__strip'), frames = strip ? strip.children : [];
  var prev = root.querySelector('[data-mk-prev]'), next = root.querySelector('[data-mk-next]'), num = root.querySelector('.mk__n');
  function step() { return frames.length > 1 ? frames[1].offsetLeft - frames[0].offsetLeft : strip.clientWidth; }
  function idx() { return Math.max(0, Math.min(frames.length - 1, Math.round(strip.scrollLeft / step()))); }
  function paint() {
    var i = idx(), end = strip.scrollLeft + strip.clientWidth >= strip.scrollWidth - 2;
    if (end) i = frames.length - 1;
    num.textContent = (i + 1) + ' / ' + frames.length;
    prev.disabled = i === 0; next.disabled = i === frames.length - 1;
  }
  function go(d) { strip.scrollTo({ left: (idx() + d) * step(), behavior: reduce ? 'auto' : 'smooth' }); }
  if (strip && frames.length) {
    prev.addEventListener('click', function () { go(-1); });
    next.addEventListener('click', function () { go(1); });
    var ticking = false;
    strip.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; paint(); }); } }, { passive: true });
    strip.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); } });
    var sx = 0, sl = 0, dragging = false, moved = false;
    strip.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      dragging = true; moved = false; sx = e.clientX; sl = strip.scrollLeft;
    });
    window.addEventListener('pointermove', function (e) {
      if (!dragging) return;
      var dx = e.clientX - sx;
      if (!moved && Math.abs(dx) > 4) { moved = true; strip.classList.add('is-drag'); }
      if (moved) strip.scrollLeft = sl - dx;
    });
    window.addEventListener('pointerup', function () {
      if (!dragging) return; dragging = false;
      if (moved) {
        strip.classList.remove('is-drag');
        var w = step(), target = Math.round(strip.scrollLeft / w);
        var dx = strip.scrollLeft - sl; if (Math.abs(dx) > w * 0.15) target = dx > 0 ? Math.ceil(strip.scrollLeft / w) : Math.floor(strip.scrollLeft / w);
        strip.scrollTo({ left: target * w, behavior: reduce ? 'auto' : 'smooth' });
      }
    });
    paint();
  }

  /* 3. the call: tap one; both verdicts show, the picked one's reason opens */
  var fork = root.querySelector('.mk__fork'), opts = root.querySelectorAll('.mk__opt'), played = false;
  [].forEach.call(opts, function (b) {
    b.addEventListener('click', function () {
      var k = b.getAttribute('data-pick');
      [].forEach.call(opts, function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
      fork.classList.add('is-picked');
      [].forEach.call(root.querySelectorAll('.mk__ans'), function (a) { a.classList.toggle('is-on', a.getAttribute('data-ans') === k); });
      track('made_pick', { case: page, pick: k });
      if (k === 'sms' && !played) { played = true; play(); }
    });
  });

  /* 4. the buddy's real welcome texts, typed in order (copy from the live Klaviyo welcome flow) */
  function play() {
    var box = root.querySelector('.mk__msgs'), src = root.querySelector('.mk__seq'); if (!box || !src) return;
    var seq = JSON.parse(src.textContent || '[]');
    if (reduce) { seq.forEach(function (s) { add(box, s); }); return; }
    var t = 350;
    seq.forEach(function (s) {
      if (s.gap) { setTimeout(function () { add(box, s); }, t); t += 700; return; }
      setTimeout(function () { var dots = typing(box); setTimeout(function () { dots.remove(); add(box, s); }, 1000); }, t);
      t += 1700;
    });
  }
  function typing(box) {
    var d = document.createElement('span'); d.className = 'mk__t'; d.setAttribute('aria-hidden', 'true');
    d.innerHTML = '<i></i><i></i><i></i>'; box.appendChild(d); return d;
  }
  function add(box, s) {
    var el = document.createElement(s.gap ? 'span' : 'p');
    el.className = s.gap ? 'mk__gap' : 'mk__b';
    el.textContent = s.gap || s.text;
    box.appendChild(el);
  }
})();

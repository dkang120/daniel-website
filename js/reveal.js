/* Case-page motion (Dec 9 2026): rows below the first screen fade up 12px once as they arrive, staggered 70ms
   within a batch; the big stats (50+, 13, 600, 10M…) count up from 0 the first time they're on screen.
   Only things below the first screen are hidden, so nothing visible ever blinks out. Off with reduced motion. */
(function () {
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var body = document.querySelector('.pdp__body');
  if (!body) return;

  /* 1. rows */
  var items = [];
  [].forEach.call(body.children, function (el) {
    if (el.classList.contains('star')) [].push.apply(items, el.children);
    else if (el.tagName !== 'SCRIPT') items.push(el);
  });
  var fold = window.innerHeight;
  var later = items.filter(function (el) { return el.getBoundingClientRect().top > fold - 24; });
  later.forEach(function (el) { el.classList.add('mrv'); });
  var io = new IntersectionObserver(function (entries) {
    var n = 0;
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.style.setProperty('--rvd', Math.min(n++ * 70, 280) + 'ms');
      e.target.classList.add('mrv-in');
      io.unobserve(e.target);
      e.target.addEventListener('transitionend', function done(ev) {
        if (ev.propertyName !== 'transform') return;
        e.target.removeEventListener('transitionend', done);
        e.target.classList.remove('mrv', 'mrv-in'); e.target.style.removeProperty('--rvd');
      });
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.01 });
  later.forEach(function (el) { io.observe(el); });

  /* 2. stats count up */
  var NUM = /^([^\d]*)(\d[\d,]*(?:\.\d+)?)(.*)$/;
  var stats = [].slice.call(document.querySelectorAll('.star__stats b')).map(function (b) {
    var m = (b.textContent || '').trim().match(NUM);
    if (!m) return null;
    var raw = m[2], dec = (raw.split('.')[1] || '').length;
    return { el: b, pre: m[1], val: parseFloat(raw.replace(/,/g, '')), post: m[3], dec: dec, comma: raw.indexOf(',') > -1, final: b.textContent };
  }).filter(Boolean);
  function fmt(s, v) {
    var t = v.toFixed(s.dec);
    if (s.comma) t = Number(t).toLocaleString('en-US', { minimumFractionDigits: s.dec, maximumFractionDigits: s.dec });
    return s.pre + t + s.post;
  }
  stats.forEach(function (s) {
    s.el.style.fontVariantNumeric = 'tabular-nums';
    s.el.style.minWidth = s.el.getBoundingClientRect().width + 'px';
    s.el.style.display = 'inline-block';
    s.el.textContent = fmt(s, 0);
  });
  var sio = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      sio.unobserve(e.target);
      var s = stats.filter(function (x) { return x.el === e.target; })[0], t0 = 0, D = 1100;
      function tick(t) {
        if (!t0) t0 = t;
        var p = Math.min(1, (t - t0) / D), k = 1 - Math.pow(1 - p, 4);
        s.el.textContent = p < 1 ? fmt(s, s.val * k) : s.final;
        if (p < 1) requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    });
  }, { threshold: 0.6 });
  stats.forEach(function (s) { sio.observe(s.el); });
})();

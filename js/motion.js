/* Motion layer (2026-12-03, after itseileenyang.com, adapted):
   1. letter-roll hover on header and footer links (desktop, fine pointer)
   2. header tucks away on scroll down and returns on scroll up (desktop)
   3. Lenis smooth wheel scrolling (desktop; native touch scrolling on phones is untouched)
   4. screen-recording loops play only while on screen
   All of it is off with prefers-reduced-motion. */
(function () {
  function mq(q) { return window.matchMedia(q).matches; }
  var reduce = mq('(prefers-reduced-motion: reduce)');
  var desktop = mq('(min-width: 1008px)');
  var fine = mq('(hover: hover) and (pointer: fine)');
  var doc = document.documentElement, body = document.body;

  /* 1. Letter roll: each character slides up and is replaced by its copy, 22ms apart */
  if (fine && !reduce && window.CSS && CSS.supports('height', '1lh')) {
    [].forEach.call(document.querySelectorAll('.header .nav a, .footer__col a, .hd__nav a, .ft__list a, .ey-links a'), function (a) {
      if (a.children.length) return;
      var text = a.textContent.trim(); if (!text) return;
      var sr = document.createElement('span'); sr.className = 'sr'; sr.textContent = text;
      var roll = document.createElement('span'); roll.className = 'roll'; roll.setAttribute('aria-hidden', 'true');
      Array.from(text).forEach(function (ch, i) {
        var c = document.createElement('span'); c.className = 'roll-c'; c.style.setProperty('--i', i);
        var inner = document.createElement('span'); inner.className = 'roll-i';
        var face = ch === ' ' ? ' ' : ch;
        inner.innerHTML = '<span class="roll-f"></span><span class="roll-f"></span>';
        inner.children[0].textContent = face; inner.children[1].textContent = face;
        c.appendChild(inner); roll.appendChild(c);
      });
      a.textContent = ''; a.appendChild(sr); a.appendChild(roll); a.classList.add('has-roll');
    });
  }

  /* 2. Header tucks away after 40px of downward scroll, returns on any scroll up */
  var header = document.getElementById('header');
  if (desktop && header && !reduce) {
    var lastY = window.scrollY, down = 0, hidden = false, ticking = false;
    var armed = false; ['wheel','touchstart','keydown'].forEach(function (t) { window.addEventListener(t, function () { armed = true; }, { passive: true, once: true }); });
    function set(h) { if (h === hidden) return; hidden = h; header.classList.toggle('header--tuck', h); }
    function onScroll() {
      ticking = false;
      var y = window.scrollY, dy = y - lastY; lastY = y;
      if (!armed || y < 160 || body.classList.contains('no-scroll') || header.contains(document.activeElement)) { down = 0; set(false); return; }
      if (dy > 0) { down += dy; if (down > 40) set(true); }
      else if (dy < -4) { down = 0; set(false); }
    }
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
    header.addEventListener('focusin', function () { set(false); });
  }

  /* 3. Lenis smooth wheel scrolling; pauses while the intro, menu, résumé preview or any dialog is open */
  var motionScript = document.currentScript;
  if (desktop && !reduce) {
    var engine = document.createElement('script');
    engine.src = motionScript.dataset.lenis;
    engine.onload = initSmoothScroll;
    document.head.appendChild(engine);
  }

  function initSmoothScroll() {
    var lenis = new window.Lenis({
      lerp: 0.11, smoothWheel: true, autoRaf: true, allowNestedScroll: true,
      prevent: function (n) { return !!(n.matches && n.matches('dialog, [role="dialog"], .rsm, .drawer, iframe, textarea')); }
    });
    window.__lenis = lenis;
    var stopped = false;
    /* the site's own scrollIntoView calls (screen rail, Work index, carousels) go through Lenis so the two never fight */
    var nativeSIV = Element.prototype.scrollIntoView;
    Element.prototype.scrollIntoView = function (o) {
      if (stopped || this.closest('dialog, [role="dialog"], .drawer')) return nativeSIV.apply(this, arguments);
      o = (o && typeof o === 'object') ? o : { block: o === false ? 'end' : 'start' };
      var r = this.getBoundingClientRect(), vh = window.innerHeight, y = window.scrollY + r.top, block = o.block || 'start';
      if (block === 'center') y -= (vh - r.height) / 2;
      else if (block === 'end') y -= vh - r.height;
      else if (block === 'start') y -= (parseFloat(getComputedStyle(this).scrollMarginTop) || 0) + (parseFloat(getComputedStyle(doc).scrollPaddingTop) || 0);
      else if (r.top >= 0 && r.bottom <= vh) return;
      lenis.scrollTo(Math.max(0, y), { immediate: o.behavior !== 'smooth', duration: 1.1, easing: function (t) { return 1 - Math.pow(1 - t, 4); } });
    };
    function syncScrollLock() {
      var lock = doc.classList.contains('dk-intro') || body.classList.contains('no-scroll') || !!document.querySelector('dialog[open]');
      if (lock && !stopped) { lenis.stop(); stopped = true; }
      else if (!lock && stopped) { lenis.start(); stopped = false; }
    }
    var locks = new MutationObserver(syncScrollLock);
    locks.observe(doc, { attributes: true, attributeFilter: ['class'] });
    locks.observe(body, { attributes: true, attributeFilter: ['class'] });
    document.querySelectorAll('dialog').forEach(function (dialog) {
      locks.observe(dialog, { attributes: true, attributeFilter: ['open'] });
    });
    syncScrollLock();
  }

  /* 7. Local time in San Ramon (header + footer) */
  var clocks = [].slice.call(document.querySelectorAll('[data-clock]'));
  if (clocks.length) {
    var fmt = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Los_Angeles', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false, timeZoneName: 'short' });
    var tick = function () { var t = fmt.format(new Date()).replace(/^24/, '00'); clocks.forEach(function (c) { c.textContent = t; c.setAttribute('aria-label', 'local time ' + t); }); };
    tick(); setInterval(tick, 1000);
  }

  /* 5. Work projects rise in as they reach the screen (ones already on screen at load stay put) */
  var projs = [].slice.call(document.querySelectorAll('.proj'));
  if (projs.length && !reduce && 'IntersectionObserver' in window) {
    var pio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); e.target.classList.remove('is-pre'); pio.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -12% 0px' });
    var belowFold = projs.filter(function (p) { return p.getBoundingClientRect().top > window.innerHeight; });
    belowFold.forEach(function (p) { p.classList.add('is-pre'); pio.observe(p); });
  }

  /* 6. "View case" label follows the cursor over a project (desktop) */
  if (fine && desktop && projs.length) {
    var cur = document.createElement('div'); cur.className = 'cur'; cur.setAttribute('aria-hidden', 'true'); cur.textContent = 'View case →';
    var origin = document.createElement('div'); origin.className = 'cur__origin';
    origin.appendChild(cur);
    body.appendChild(origin);
    var cx = 0, cy = 0, tx = 0, ty = 0, raf = null;
    function loop() { cx += (tx - cx) * (reduce ? 1 : 0.22); cy += (ty - cy) * (reduce ? 1 : 0.22); origin.style.transform = 'translate(' + cx + 'px,' + cy + 'px)'; raf = Math.abs(tx - cx) + Math.abs(ty - cy) > 0.3 ? requestAnimationFrame(loop) : null; }
    function hideCursor() {
      cur.classList.remove('on');
      if (raf) cancelAnimationFrame(raf);
      raf = null;
    }
    projs.forEach(function (p) {
      var media = p.querySelector('.proj__media');
      media.addEventListener('mouseenter', function (e) { cx = tx = e.clientX; cy = ty = e.clientY; cur.classList.add('on'); loop(); });
      media.addEventListener('mousemove', function (e) { tx = e.clientX; ty = e.clientY; if (!raf) raf = requestAnimationFrame(loop); });
      media.addEventListener('mouseleave', hideCursor);
    });
    window.addEventListener('scroll', hideCursor, { passive: true });
  }

  /* 4. Screen-recording loops: play while at least a quarter is visible, pause otherwise.
     Reduced motion or Save-Data keeps the still poster. */
  var vids = [].slice.call(document.querySelectorAll('video.loop'));
  var save = navigator.connection && navigator.connection.saveData;
  if (vids.length && !reduce && !save && 'IntersectionObserver' in window) {
    var visible = new Set();
    function updateVideo(v) {
      if (document.hidden || !visible.has(v)) { v.pause(); return; }
      if (v.preload !== 'auto') v.preload = 'auto';
      var playback = v.play();
      if (playback) playback.catch(function () {});
    }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting && e.intersectionRatio >= 0.25) visible.add(e.target);
        else visible.delete(e.target);
        updateVideo(e.target);
      });
    }, { threshold: 0.25 });
    vids.forEach(function (v) { v.muted = true; io.observe(v); });
    document.addEventListener('visibilitychange', function () { vids.forEach(updateVideo); });
  }
})();

/* Home strip, Work rows, closing billboard, swipe dots, phone menu, email copy, video play and pause. No layout depends on this file: without it the strips are plain sideways scrolls. */
(function () {
  var D = document, R = D.documentElement, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, p) { return (p || D).querySelector(s); };
  function sb() { R.style.setProperty('--sb', innerWidth - R.clientWidth + 'px'); }

  var phone = matchMedia('(max-width:800px)'), mouse = matchMedia('(hover:hover)'); sb(); addEventListener('resize', sb);

  /* Home strip: three copies end to end, so it never runs out. It drifts by itself, waits under the pointer, and can be dragged, swiped or scrolled sideways.
     The picture in the middle (or under the pointer) is lit: colour, caption, and a cut between its own pictures. Hovering a result brings its project over. */
  var strip = $('.strip'); if (strip) (function () {
    var track = strip.firstElementChild, set = [].slice.call(track.children), n = set.length, res = $('.res');
    set.forEach(function (s) { s.draggable = false; });
    var copy = function () { return set.map(function (s) { var c = s.cloneNode(true); c.tabIndex = -1; c.setAttribute('aria-hidden', 'true'); return c; }); };
    copy().forEach(function (c) { track.insertBefore(c, set[0]); }); copy().forEach(function (c) { track.appendChild(c); });
    strip.classList.add('run');
    var S = [].slice.call(track.children), x = 0, W = 0, lit = null, hover = null, drag = null, v = 0, go = null, last = 0, cut = 0;
    var mid = function (s) { return s.offsetLeft + s.offsetWidth / 2; }, centre = function (k) { return mid(S[n + k]) - innerWidth / 2; };
    var size = function () { var w = S[n].offsetLeft - S[0].offsetLeft; if (W) x *= w / W; W = w; };
    var near = function (to) { return [to - W, to, to + W].sort(function (a, b) { return Math.abs(a - x) - Math.abs(b - x); })[0]; };
    var light = function (s) {
      if (s === lit) return; var clip;
      if (lit) { lit.classList.remove('lit'); if (clip = $('video', lit)) clip.pause(); var was = lit.querySelectorAll('img'); if (was.length > 1) [].forEach.call(was, function (e, i) { e.classList.toggle('on', !i); }); }
      lit = s; cut = 0; s.classList.add('lit'); if (!calm && (clip = $('video', s))) { var p = clip.play(); if (p) p.catch(function () {}); }
    };
    function frame(t) {
      var d = Math.min(50, t - last) / 1000; last = t;
      if (go !== null) { v = 0; x += (go - x) * (calm ? 1 : Math.min(1, d * 5)); if (Math.abs(go - x) < .5) go = null; }
      else if (!drag) { x += v * d; v *= Math.pow(.04, d); if (!calm && !hover && !$('.res a:hover') && !$('.st:focus-visible', strip)) x += 22 * d; }
      if (go === null) { var o = x; if (x < W * .5) x += W; if (x >= W * 1.5) x -= W; if (drag) drag.o += x - o; }
      track.style.transform = 'translate3d(' + -x + 'px,0,0)';
      var c = x + innerWidth / 2; light(hover || S.reduce(function (a, b) { return Math.abs(mid(a) - c) <= Math.abs(mid(b) - c) ? a : b; }));
      /* on a phone a picture can be half off the screen: its caption slides along to stay on it */
      var cap = $('.cap', lit), at = lit.offsetLeft - x, edge = Math.min(innerWidth - 20 - cap.offsetWidth - at, Math.max(0, Math.min(lit.offsetWidth - cap.offsetWidth, 20 - at))); if (lit._cx !== edge) cap.style.left = (lit._cx = edge) + 'px';
      var p = calm ? [] : lit.querySelectorAll('img'); if (p.length > 1) { cut += d; var k = Math.floor(cut / (hover === lit ? .75 : 1.6)) % p.length; if (p[k].complete) [].forEach.call(p, function (e, j) { e.classList.toggle('on', j === k); }); }
      requestAnimationFrame(frame);
    }
    S.forEach(function (s) {
      s.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse' && mouse.matches && !drag) hover = s; });
      s.addEventListener('pointerleave', function () { hover = null; });
      s.addEventListener('focus', function () { if (s.matches(':focus-visible')) go = near(mid(s) - innerWidth / 2); });
    });
    strip.addEventListener('scroll', function () { strip.scrollLeft = 0; });   /* a browser may scroll to a focused link by itself */
    strip.addEventListener('pointerdown', function (e) { if (e.button) return; drag = { x: e.clientX, o: x, t: e.timeStamp, l: e.clientX, m: 0 }; go = null; v = 0; });
    addEventListener('pointermove', function (e) {
      if (!drag) return; v = (drag.l - e.clientX) / Math.max(1, e.timeStamp - drag.t) * 1000; drag.l = e.clientX; drag.t = e.timeStamp; drag.m = Math.max(drag.m, Math.abs(e.clientX - drag.x));
      if (drag.m > 4) { hover = null; strip.classList.add('drag'); x = drag.o + drag.x - e.clientX; }
    });
    var up = function (e) {
      if (!drag) return; var m = drag.m; drag = null; strip.classList.remove('drag'); if (m <= 4) { v = 0; return; }
      if (calm) v = 0;
      var hold = function (c) { c.preventDefault(); c.stopPropagation(); }; strip.addEventListener('click', hold, true); setTimeout(function () { strip.removeEventListener('click', hold, true); }, 60);   /* a drag never opens a page */
      if (e.pointerType === 'mouse' && mouse.matches) { var at = D.elementFromPoint(e.clientX, e.clientY); hover = at && at.closest('.st'); }
    };
    addEventListener('pointerup', up); addEventListener('pointercancel', up);
    strip.addEventListener('wheel', function (e) { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) { e.preventDefault(); go = null; x += e.deltaX; } }, { passive: false });
    res.querySelectorAll('[data-k]').forEach(function (a) { a.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') go = near(centre(+a.dataset.k)); }); });
    addEventListener('resize', size); size(); x = centre(1);
    requestAnimationFrame(function (t) { last = t; frame(t); });
    /* the second and third pictures of a project come once the page is in */
    var more = function () { S.forEach(function (s) { var f = $('[data-more]', s); if (f && !calm) f.dataset.more.split(' ').forEach(function (u) { var i = new Image(); i.alt = ''; i.draggable = false; i.src = u; f.appendChild(i); }); }); };
    if (D.readyState === 'complete') more(); else addEventListener('load', more);
  })();

  /* Work: the row being read is lit, and its pictures drift to the end and back until someone takes over. */
  var wp = $('.wp'); if (wp) (function () {
    var over = null, lit = null, last = 0, rows = [].map.call(wp.querySelectorAll('.rw'), function (el) {
      var r = { el: el, s: $('.rs', el), hold: 0, way: 1, pos: null }, stop = function () { r.hold = performance.now() + 2500; r.pos = null; };
      el.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse' && mouse.matches) over = r; }); el.addEventListener('pointerleave', function () { over = null; });
      ['wheel', 'pointerdown', 'touchmove'].forEach(function (k) { r.s.addEventListener(k, stop, { passive: true }); });
      r.s.addEventListener('click', function () { $('a', el).click(); });   /* the pictures open the project too; the link beside them is the one for keyboards */
      return r;
    });
    requestAnimationFrame(function frame(t) {
      var d = Math.min(50, t - last) / 1000, c = innerHeight * .46; last = t;
      var off = function (r) { var q = r.el.getBoundingClientRect(); return Math.abs(q.top + q.height / 2 - c); };
      var n = over || rows.reduce(function (a, b) { return off(a) <= off(b) ? a : b; });
      if (n !== lit) { if (lit) lit.el.classList.remove('lit'); lit = n; n.el.classList.add('lit'); n.pos = null; }
      var s = n.s, max = s.scrollWidth - s.clientWidth;
      if (!calm && max > 4 && t > n.hold && !s.matches(':hover,:focus-visible')) { var p = (n.pos === null ? s.scrollLeft : n.pos) + 22 * d * n.way; if (p >= max) { p = max; n.way = -1; } if (p <= 0) { p = 0; n.way = 1; } n.pos = p; s.scrollLeft = p; } else n.pos = null;
      requestAnimationFrame(frame);
    });
  })();

  /* an application link (?for=company) can land on any page; the billboard at the end of Work names the company */
  var who = /[?&]for=([a-z0-9-]{2,24})(&|$)/i.exec(location.search);
  try { if (who) sessionStorage.setItem('for', who[1]); who = who ? who[1] : sessionStorage.getItem('for'); } catch (e) { who = who && who[1]; }
  var bb = $('.bb'); if (bb) {
    var bi = $('.bb__in'), bh = $('.bb__h > span');
    var box = $('.bb__b'), fit = function () {
      bi.style.setProperty('--k', box.clientWidth / (innerWidth <= 600 ? 1750 : 3300));
      bh.parentNode.style.fontSize = ''; if (bh.offsetWidth > 1500) bh.parentNode.style.fontSize = Math.floor(350 * 1500 / bh.offsetWidth) + 'px';
    };
    if (who) bh.textContent = 'hiring, ' + who.toLowerCase().replace(/-+/g, ' ').trim() + '?';
    fit(); addEventListener('resize', fit); if (D.fonts && D.fonts.ready) D.fonts.ready.then(fit);
  }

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
    if (b.classList.contains('bb__b')) {                      /* the billboard answers on the board itself */
      var h = $('.bb__h', b), tell = $('#bb-say'), sign = function (m, said) { if (!h._was) { h._was = h.innerHTML; h._fs = h.style.fontSize; } h.innerHTML = m; h.style.fontSize = ''; if (h.offsetWidth > 1500) h.style.fontSize = Math.floor(350 * 1500 / h.offsetWidth) + 'px'; tell.textContent = said; clearTimeout(b._t); b._t = setTimeout(function () { h.innerHTML = h._was; h.style.fontSize = h._fs; h._was = ''; tell.textContent = ''; }, 2600); };
      var fail = function () { sign('kangd4u<br>@gmail.com', 'kangd4u@gmail.com'); };
      if (navigator.clipboard) navigator.clipboard.writeText('kangd4u@gmail.com').then(function () { sign('email<br>copied.', 'Email copied'); }, fail); else fail();
      try { posthog.capture('email_copied', { from: 'billboard' }); } catch (x) {}
      return;
    }
    var say = function (x) { var was = b.dataset.t || (b.dataset.t = b.textContent), name = b.dataset.n || (b.dataset.n = b.getAttribute('aria-label') || ''); if (!b.style.minWidth && !b.closest('.mn')) b.style.minWidth = b.offsetWidth + 'px'; b.textContent = x; if (name) b.setAttribute('aria-label', x === 'copied' ? 'Email address copied' : name); clearTimeout(b._t); b._t = setTimeout(function () { b.textContent = was; if (name) b.setAttribute('aria-label', name); }, 2200); };
    if (navigator.clipboard) navigator.clipboard.writeText('kangd4u@gmail.com').then(function () { say('copied'); }, function () { say('kangd4u@gmail.com'); }); else say('kangd4u@gmail.com');
    try { posthog.capture('email_copied'); } catch (x) {}
  });

  /* clips: they play while on screen. A tap on the clip or on its button pauses and plays. With reduced motion they show their first frame and wait for a tap. */
  var clips = D.querySelectorAll('video:not([controls]):not(.fm__v):not(.st video)'), start = function (v) { v.preload = 'auto'; var p = v.play(); if (p) p.catch(function () {}); };
  var io = window.IntersectionObserver && new IntersectionObserver(function (es) { es.forEach(function (x) { var v = x.target; v._in = x.isIntersecting; if (v._in && !calm && !v._off) start(v); else if (!v._in) v.pause(); }); }, { rootMargin: '10%' });
  clips.forEach(function (v) {
    var b = D.createElement('button'), set = function () { b.textContent = v.paused ? 'play' : 'pause'; b.setAttribute('aria-label', (v.paused ? 'Play' : 'Pause') + ' the clip'); };
    var flip = function () { if (v.paused) { v._off = false; start(v); } else { v._off = true; v.pause(); } };
    b.type = 'button'; b.className = 'pp'; b.addEventListener('click', flip); v.addEventListener('click', flip); v.addEventListener('play', set); v.addEventListener('pause', set); set();
    v.after(b); if (io) io.observe(v);
  });
})();

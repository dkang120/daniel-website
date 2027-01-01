/* Home circle, work grid, billboard, swipe dots, menu, email copy, video play and pause. Every page reads without this file: Home's pictures then sit in rows under the line. */
(function () {
  var D = document, R = D.documentElement, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, p) { return (p || D).querySelector(s); };
  function sb() { R.style.setProperty('--sb', innerWidth - R.clientWidth + 'px'); }

  var phone = matchMedia('(max-width:800px)'), mouse = matchMedia('(hover:hover)'); sb(); addEventListener('resize', sb);

  /* a moving picture, on Home and Work: more(el) brings in the rest of its pictures, cuts(el) runs them while it is lit */
  var more = function (el) { var f = $('[data-more]', el); if (!f) return; f.dataset.more.split(' ').forEach(function (u) { var i = new Image(); i.alt = ''; i.draggable = false; i.src = u; f.appendChild(i); }); f.removeAttribute('data-more'); };
  var show = function (el, k) { var p = $('.fr', el).children; if (p.length > 1 && (p[k].complete !== false)) [].forEach.call(p, function (e, j) { e.classList.toggle('on', j === k); }); };
  var clipsIn = function (box) {
    if (calm || !window.IntersectionObserver) return;
    var see = new IntersectionObserver(function (es) { es.forEach(function (e) { if (!e.isIntersecting) return e.target.pause(); var p = e.target.play(); if (p) p.catch(function () {}); }); });
    box.querySelectorAll('video').forEach(function (v) { see.observe(v); });
  };

  /* Home: the pictures circle the line slowly. Nothing a visitor does moves them; a keyboard holds them still while a picture is focused, and reduced motion never starts them.
     The picture under the pointer (on a phone, the one at the bottom) is lit: full colour, a little bigger, its caption, and a cut between its own pictures. */
  var hm = $('.hm'); if (hm) (function () {
    var LAP = 200, S = [].slice.call(hm.querySelectorAll('.st')), n = S.length, lit = null, at = null, turn = 0, last = 0, cut = 0, path = [], box = [], sway = 0, cx, cy;
    hm.classList.add('run'); S.forEach(function (s) { s.draggable = false; });
    function size() {
      var W = hm.clientWidth, H = hm.clientHeight, small = phone.matches, a = small ? Math.min(W * .19, H * .125) : Math.max(84, Math.min(W * .106, H * .176, 200)), room = small ? 92 : W < 1000 ? 84 : 66, tall = a * 1.155;
      var ry = (H - room - 6 - tall) / 2, rx = small ? W / 2 - 8 : Math.min(W / 2 - 24 - a * .62, ry * 2.45);
      cx = W / 2; cy = 6 + tall / 2 + ry; hm.style.setProperty('--cy', cy + 'px');
      box = S.map(function (s) { var r = +s.style.getPropertyValue('--r'), w = a * Math.sqrt(r); s.style.setProperty('--w', w + 'px'); return [w, w / r, $('.cap', s).offsetWidth / 2 + 12]; });
      /* a true oval. Pictures ease off a little around the two ends (halfway between even spacing and an orbit's own pace), so the turn stays soft; sway is how far each one drifts off the line */
      sway = a * (small ? .025 : .035);
      var i, pts = [], len = [0], N = 720; for (i = 0; i <= N; i++) { var t = i / N * 2 * Math.PI + Math.PI / 2; pts.push([Math.cos(t) * rx, Math.sin(t) * ry]); if (i) len.push(len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); }
      var P = len[N]; len = len.map(function (l, i) { return l / P + i / N; });
      path = []; var j = 0; for (i = 0; i <= N; i++) { var want = i / N * len[N]; while (j < N - 1 && len[j + 1] < want) j++; var k = (want - len[j]) / (len[j + 1] - len[j]); path.push([pts[j][0] + (pts[j + 1][0] - pts[j][0]) * k, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * k]); }
      place();
    }
    function spot(i) { var q = (((i / n + turn) % 1) + 1) % 1 * 720, a = Math.floor(q), f = q - a, p = path[a], r = path[a + 1]; var c = turn * 120; return [p[0] + (r[0] - p[0]) * f + Math.sin(c / (2.1 + i % 3 * .35) + i * 2.4) * sway, p[1] + (r[1] - p[1]) * f + Math.cos(c / (2.4 + i % 4 * .3) + i * 1.7) * sway]; }
    function place() { S.forEach(function (s, i) { var p = spot(i); s._y = p[1]; if (s !== lit) s.classList.toggle('up', mouse.matches && p[1] < 0);   /* captions sit outside the circle, clear of the words */
      var h = box[i][2], x = cx + p[0], o = Math.round(Math.max(h - x, 0) + Math.min(2 * cx - h - x, 0)); if (o !== s._o) s.style.setProperty('--x', (s._o = o) + 'px');   /* a caption near the edge slides back onto the screen */
      s.style.transform = 'translate3d(' + (cx + p[0] - box[i][0] / 2) + 'px,' + (cy + p[1] - box[i][1] / 2) + 'px,0)'; }); }
    function under() {
      var key = $('.st:focus-visible', hm); if (key) return key;
      if (!mouse.matches) return S.reduce(function (a, b) { return a._y >= b._y ? a : b; });
      var e = at && D.elementFromPoint(at.x, at.y); return e && e.closest('.st');   /* they move under a resting pointer, so this is asked on every frame */
    }
    function light(s) { if (s === lit) return; if (lit) { lit.classList.remove('lit'); show(lit, 0); } lit = s; cut = 0; if (s) s.classList.add('lit'); }
    function frame(t) {
      var d = Math.min(50, t - last) / 1000; last = t;
      if (!calm && !$('.st:focus-visible', hm)) { turn += d / LAP; place(); }
      light(under());
      if (lit && !calm) { cut += d; show(lit, Math.floor(cut / (mouse.matches ? .9 : 1.6)) % $('.fr', lit).children.length); }
      requestAnimationFrame(frame);
    }
    addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') at = { x: e.clientX, y: e.clientY }; }, { passive: true });
    R.addEventListener('pointerleave', function () { at = null; });
    size(); addEventListener('resize', size); if (D.fonts) D.fonts.ready.then(size); clipsIn(hm); requestAnimationFrame(function (t) { last = t; frame(t); });
    var all = function () { S.forEach(more); }; if (D.readyState === 'complete') all(); else addEventListener('load', all);
  })();

  /* Work: a square under the pointer gets its colour back and runs through its pictures */
  var gd = $('.gd'); if (gd) {
    clipsIn(gd);
    gd.querySelectorAll('.tl').forEach(function (s) {
      var run = 0, k = 0, on = function () { if (run) return; more(s); s.classList.add('lit'); k = 0; run = calm ? 1 : setInterval(function () { var c = $('.fr', s).children; k = (k + 1) % c.length; show(s, k); }, 900); };
      var off = function () { clearInterval(run); run = 0; s.classList.remove('lit'); show(s, 0); };
      s.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') on(); }); s.addEventListener('pointerleave', off);
      s.addEventListener('focus', function () { if (s.matches(':focus-visible')) on(); }); s.addEventListener('blur', off);
    });
  }

  /* an application link (?for=company) can land on any page; the billboard at the end of Work names the company */
  var who = /[?&]for=([a-z0-9-]{2,24})(&|$)/i.exec(location.search);
  try { if (who) sessionStorage.setItem('for', who[1]); who = who ? who[1] : sessionStorage.getItem('for'); } catch (e) { who = who && who[1]; }
  var bb = $('.bb'); if (bb) {
    var bi = $('.bb__in'), bh = $('.bb__h > span');
    var box = $('.bb__b'), fit = function () {
      bi.style.setProperty('--k', box.clientWidth / 1300);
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

  /* menu */
  var mn = $('.mn'); if (mn) {
    mn.addEventListener('toggle', function () { R.style.overflow = mn.open ? 'hidden' : ''; });
    mn.addEventListener('click', function (e) { if (e.target.closest('a')) mn.open = false; });
    D.addEventListener('click', function (e) { if (mn.open && !mn.contains(e.target)) { mn.open = false; } });   /* a click beside the panel closes it */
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
  var clips = D.querySelectorAll('video:not([controls]):not(.fm__v):not(.fr video)'), start = function (v) { v.preload = 'auto'; var p = v.play(); if (p) p.catch(function () {}); };
  var io = window.IntersectionObserver && new IntersectionObserver(function (es) { es.forEach(function (x) { var v = x.target; v._in = x.isIntersecting; if (v._in && !calm && !v._off) start(v); else if (!v._in) v.pause(); }); }, { rootMargin: '10%' });
  clips.forEach(function (v) {
    var b = D.createElement('button'), set = function () { b.textContent = v.paused ? 'play' : 'pause'; b.setAttribute('aria-label', (v.paused ? 'Play' : 'Pause') + ' the clip'); };
    var flip = function () { if (v.paused) { v._off = false; start(v); } else { v._off = true; v.pause(); } };
    b.type = 'button'; b.className = 'pp'; b.addEventListener('click', flip); v.addEventListener('click', flip); v.addEventListener('play', set); v.addEventListener('pause', set); set();
    v.after(b); if (io) io.observe(v);
  });
})();

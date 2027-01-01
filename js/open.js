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
     The picture under the pointer (on a phone, the one at the bottom) is lit: full colour, a little bigger, its caption (not on a phone), and a cut between its own pictures. */
  var hm = $('.hm'); if (hm) (function () {
    var LAP = 200, S = [].slice.call(hm.querySelectorAll('.st')), n = S.length, lit = null, at = null, turn = 0, last = 0, cut = 0, path = [], box = [], sway = 0, cx, cy;
    hm.classList.add('run'); S.forEach(function (s) { s.draggable = false; });
    function size() {
      var W = hm.clientWidth, H = hm.clientHeight, small = phone.matches, a = small ? Math.min(W * .19, H * .125) : Math.max(84, Math.min(W * .106, H * .176, 200)), room = small ? 26 : W < 1000 ? 84 : 66, tall = a * 1.155;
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

  D.addEventListener('click', function (e) { if (e.target.closest('a.bb__b')) try { posthog.capture('email_opened', { from: 'billboard' }); } catch (x) {} });   /* the billboard is a mailto link */
  D.addEventListener('click', function (e) {
    var b = e.target.closest('[data-mail]'); if (!b) return;
    var say = function (x) { var was = b.dataset.t || (b.dataset.t = b.textContent), name = b.dataset.n || (b.dataset.n = b.getAttribute('aria-label') || ''); if (!b.style.minWidth && !b.closest('.mn')) b.style.minWidth = b.offsetWidth + 'px'; b.textContent = x; if (name) b.setAttribute('aria-label', x === 'copied' ? 'Email address copied' : name); clearTimeout(b._t); b._t = setTimeout(function () { b.textContent = was; if (name) b.setAttribute('aria-label', name); }, 2200); };
    if (navigator.clipboard) navigator.clipboard.writeText('kangd4u@gmail.com').then(function () { say('copied'); }, function () { say('kangd4u@gmail.com'); }); else say('kangd4u@gmail.com');
    try { posthog.capture('email_copied'); } catch (x) {}
  });

  /* Beyond: an open space that wraps around. Drag, scroll or the arrow keys move through it; on its own it drifts a little. A tap brings a photo close, another lets it go. */
  (function () {
    var sea = $('.sea'); if (!sea || !window.PointerEvent) return;
    var WIDE = [['life-olives', 'life-byodoin', 'film', 'life-nara-deer', 'sea-cafe', 'life-cafe-hopping'], ['life-han-river', 'life-ramallah', 'title', 0, 'life-seoul', 'about-portrait'], ['life-osaka-street', 'life-uji-bridge', 'sea-sunset', 'hero-portrait', 'life-yummy-matcha', 'about-portrait-seoul']],
      TALL = [['life-seoul', 'life-byodoin', 'life-nara-deer'], ['title', 0, 'life-ramallah'], ['film', 'sea-sunset', 'life-cafe-hopping'], ['life-uji-bridge', 'about-portrait-seoul', 'life-osaka-street'], ['life-han-river', 'sea-cafe', 'hero-portrait'], ['about-portrait', 'life-olives', 'life-yummy-matcha']];
    var F = [].slice.call(sea.querySelectorAll('[data-n]')), by = {}, W, H, ww, wh, x = 0, y = 0, vx = 0, vy = 0, tx = null, ty = null, last = 0, clock = 0, near = null, lit = null, at = null, down = null, moved = 0, rest = 0, lean = [0, 0];
    F.forEach(function (e) { by[e.dataset.n] = e; }); sea.classList.add('adrift');
    function size() {
      W = sea.clientWidth; H = sea.clientHeight; var small = W <= 800, g = small ? TALL : WIDE, cols = g[0].length, rows = g.length;
      var cw = small ? Math.max(W / 2, 176) : Math.max(W / 4.15, 250), ch = small ? Math.max(H / 2.9, 252) : Math.max(H / 2.05, 350), a = Math.min(cw * (small ? .76 : .66), (ch - 58) * .8);
      ww = cw * cols; wh = ch * rows;
      var drop = small ? [0, .12, -.05] : [.06, -.13, 0, 0, -.1, .12];
      g.forEach(function (r, j) { r.forEach(function (n, i) { if (!n) return; var e = by[n], t = n === 'title', k = i + j * cols;
        if (!t) { var q = +e.style.getPropertyValue('--r'), w = Math.min(a * Math.sqrt(q) * e.dataset.k, cw * .9, (ch - (small ? 104 : 64)) * q); e.style.setProperty('--w', w + 'px'); e._w = w; e._h = w / q + (small ? 40 : 0); } else { e._w = e.offsetWidth; e._h = e.offsetHeight - 40; }
        e._x = cw * (i + (t ? 1 : .5)) + (t ? 0 : Math.sin(k * 2.3) * cw * .05); e._y = ch * (j + .5 + (t ? 0 : drop[i])) + (t ? 0 : Math.cos(k * 1.9) * ch * .035); e._k = k; }); });
      if (!size.did) { size.did = 1; x = W / 2 - by.title._x; y = (small ? H * .46 : H / 2 + 16) - by.title._y; }
      place();
    }
    var wrap = function (v, m) { return ((v % m) + m * 1.5) % m - m / 2; };
    function place() { F.forEach(function (e) { var k = e._k, s = near ? 0 : 1, d = e === by.title ? 0 : 5;
      e._u = wrap(e._x + x - W / 2, ww) + W / 2; e._v = wrap(e._y + y - H / 2, wh) + H / 2;
      var dx = (Math.sin(clock / (3.1 + k % 4 * .5) + k * 2.4) * d + lean[0] * (4 + k % 5 * 3)) * s, dy = (Math.cos(clock / (3.6 + k % 3 * .6) + k * 1.7) * (d + 2) + lean[1] * (4 + k % 5 * 3)) * s;
      e.style.transform = 'translate3d(' + (e._u - e._w / 2 + dx) + 'px,' + (e._v - e._h / 2 + dy) + 'px,0)'; }); }
    function light(e) { if (e === lit) return; if (lit) lit.classList.remove('lit'); lit = e; if (e) e.classList.add('lit'); }
    function go(e) { tx = x + W / 2 - e._u; ty = y + H / 2 + 14 - e._v; vx = vy = 0; if (calm) { x = tx; y = ty; tx = null; place(); } }
    var vid = $('video', sea);
    function open(e) {
      if (e) seen(); if (near) { near.classList.remove('near'); if (near === by.film) { vid.pause(); } }
      near = e; sea.classList.toggle('close', !!e); if (!e) return;
      var z = Math.min((H - 150) / (e._h + 24), (W - 40) / e._w, W <= 800 ? 2.6 : 2.1); e.style.setProperty('--z', Math.max(1, z).toFixed(3)); e.classList.add('near'); light(e); go(e);
      if (e === by.film) { vid.preload = 'auto'; vid.muted = false; var p = vid.play(); if (p) p.catch(function () { vid.muted = true; vid.play().catch(function () {}); }); }
      try { posthog.capture('beyond_photo', { photo: e.dataset.n }); } catch (q) {}
    }
    function seen() { sea.classList.add('seen'); }
    sea.addEventListener('pointerdown', function (e) { if (e.button) return; down = { x: e.clientX, y: e.clientY, t: e.timeStamp, id: e.pointerId, on: e.target.closest('.fl') }; moved = 0; vx = vy = 0; tx = null; });
    addEventListener('pointermove', function (e) {
      if (e.pointerType === 'mouse') at = { x: e.clientX, y: e.clientY };
      if (!down || e.pointerId !== down.id) return;
      var dx = e.clientX - down.x, dy = e.clientY - down.y, dt = Math.max(8, e.timeStamp - down.t); moved += Math.abs(dx) + Math.abs(dy);
      if (moved < 7) return; if (near) open(null); sea.classList.add('held'); seen();
      x += dx; y += dy; vx = vx * .6 + dx / dt * 400; vy = vy * .6 + dy / dt * 400; down.x = e.clientX; down.y = e.clientY; down.t = e.timeStamp; if (calm) place();
    }, { passive: true });
    var up = function (e) { if (!down || e.pointerId !== down.id) return; if (e.timeStamp - down.t > 90 || calm) vx = vy = 0; down = null; sea.classList.remove('held'); rest = 1.2; };
    addEventListener('pointerup', up); addEventListener('pointercancel', up);
    sea.addEventListener('click', function (e) { if (moved >= 7) { moved = 0; return; } var f = e.target.closest('.fl'); open(f && f !== near ? f : null); });
    sea.addEventListener('wheel', function (e) { if (e.ctrlKey) return; e.preventDefault(); if (near) open(null); seen(); tx = null; var m = e.deltaMode ? 30 : 1; x -= (e.shiftKey ? e.deltaY : e.deltaX) * m; y -= (e.shiftKey ? 0 : e.deltaY) * m; rest = 1.2; if (calm) place(); }, { passive: false });
    addEventListener('keydown', function (e) { var s = { ArrowLeft: [1, 0], ArrowRight: [-1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[e.key]; if (e.key === 'Escape' && near) return open(null); if (!s || $('.mn[open]')) return; e.preventDefault(); if (near) open(null); seen(); tx = (tx === null ? x : tx) + s[0] * 180; ty = (ty === null || tx === null ? y : ty) + s[1] * 180; if (calm) { x = tx; y = ty; tx = ty = null; place(); } });
    sea.addEventListener('focusin', function (e) { var f = e.target.closest('.fl'); if (f && e.target.matches(':focus-visible')) { sea.scrollTop = sea.scrollLeft = 0; if (near && near !== f) open(null); if (!near) go(f); light(f); } });
    R.addEventListener('pointerleave', function () { at = null; });
    function frame(t) {
      var d = Math.min(50, t - last) / 1000; last = t;
      if (!D.hidden) {
        clock += d; rest = Math.max(0, rest - d); var key = $('.fl :focus-visible', sea);
        if (tx !== null) { var q = 1 - Math.pow(.0025, d); x += (tx - x) * q; y += (ty - y) * q; if (Math.abs(tx - x) + Math.abs(ty - y) < .5) { x = tx; y = ty; tx = ty = null; } }
        else if (!down) { x += vx * d; y += vy * d; var f = Math.pow(.08, d); vx *= f; vy *= f; if (!near && !key && !rest && !(lit && at)) { x -= 9 * d; y -= 4 * d; } }
        var lx = at && !down ? at.x / W * -2 + 1 : 0, ly = at && !down ? at.y / H * -2 + 1 : 0, l = 1 - Math.pow(.06, d); lean[0] += (lx - lean[0]) * l; lean[1] += (ly - lean[1]) * l;
        place();
        if (!near && !key && !down) { if (at && mouse.matches) { var o = D.elementFromPoint(at.x, at.y); light(o && o.closest('.fl')); } else if (mouse.matches) light(null); }
      }
      requestAnimationFrame(frame);
    }
    size(); addEventListener('resize', function () { if (near) open(null); size(); }); if (D.fonts) D.fonts.ready.then(size);
    sea.addEventListener('scroll', function () { sea.scrollTop = sea.scrollLeft = 0; });
    if (calm) sea.addEventListener('pointerover', function (e) { light(e.target.closest('.fl')); }); else requestAnimationFrame(function (t) { last = t; frame(t); });
  })();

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

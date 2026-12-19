/* Intro mockups (preview only). ?iv=a|b|c|d picks a version, &t=ms freezes it at that moment for screenshots.
   a: calm print  b: name first  c: contact sheet  d: dk tile */
(function () {
  var q = new URLSearchParams(location.search), V = q.get('iv'); if (!V) return;
  var root = document.documentElement, FZ = q.has('t') ? +q.get('t') : -1;
  root.classList.add('dk-intro', 'iv-' + V);
  var ALL = [['cafe','café hopping'],['nara','nara'],['bridge','uji'],['sf','san francisco'],['sunset','jerusalem'],['dusk','jerusalem'],['mirror','seoul'],['river','han river'],['uji','uji']];
  var DAY = V === 'a' ? [ALL[0], ALL[1], ALL[3], ALL[6], ALL[8]] : ALL, n = DAY.length;
  // timings per version: when photos start, beat per photo, hold on last
  var T = { a: [500, 560, 700], b: [1150, 230, 500], c: [0, 90, 650], d: [650, 150, 450] }[V];
  var START = T[0], BEAT = T[1], HOLD = T[2], STOP = START + (n - 1) * BEAT + HOLD, OPEN = 760;
  if (V === 'c') STOP = n * BEAT + 420 + HOLD;
  var box = document.createElement('div'); box.className = 'dki dkm dkm--' + V; box.setAttribute('aria-hidden', 'true');
  var src = function (d) { return 'images/intro/day-' + d[0] + '.webp?v=2'; };
  var ph, ims = [], cap, cnt, extra = {};
  if (V === 'c') {
    box.innerHTML = '<div class="dkm__sheet"></div><p class="dkm__sc"><b>daniel kang</b><span>9 frames · 2024–26</span></p>';
    var sh = box.firstChild;
    DAY.forEach(function (d, i) { var c = document.createElement('div'); c.className = 'dkm__cell'; var m = new Image(); m.src = src(d); m.alt = ''; c.appendChild(m); sh.appendChild(c); ims.push(c); });
    ph = ims[n - 1];
  } else if (V === 'd') {
    box.innerHTML = '<div class="dkm__tile"><div class="dkm__ph"></div><b>dk</b></div><p class="dkm__tc">daniel kang</p>';
    ph = box.querySelector('.dkm__ph'); extra.mark = box.querySelector('.dkm__tile b'); extra.tile = box.firstChild; extra.tc = box.querySelector('.dkm__tc');
    DAY.forEach(function (d) { var m = new Image(); m.src = src(d); m.alt = ''; ph.appendChild(m); ims.push(m); });
  } else {
    box.innerHTML = (V === 'b' ? '<div class="dkm__name"><h1><span>daniel kang</span></h1><p><span>marketing &amp; sales · san ramon, ca</span></p></div>' : '') +
      '<div class="dki__print"><div class="dki__ph"></div><p class="dki__cap"><b>' + (V === 'b' ? '' : 'daniel kang') + '</b><span></span></p></div>';
    var pr = box.querySelector('.dki__print'); ph = pr.firstChild; cap = pr.querySelector('.dki__cap span'); extra.print = pr;
    DAY.forEach(function (d) { var m = new Image(); m.src = src(d); m.alt = ''; ph.appendChild(m); ims.push(m); });
    if (V === 'b') { extra.h = box.querySelector('.dkm__name h1 span'); extra.p = box.querySelector('.dkm__name p span'); extra.name = box.querySelector('.dkm__name'); }
  }
  document.body.appendChild(box);
  var cl = function (x) { return Math.min(1, Math.max(0, x)); }, eo = function (x) { x = cl(x); return 1 - Math.pow(1 - x, 3); };
  var shown = -1;
  function draw(t) {
    if (V === 'c') {
      ims.forEach(function (c, i) { var s = i * BEAT, k = eo((t - s) / 380); c.style.opacity = k; c.style.transform = 'translateY(' + (10 * (1 - k)) + 'px) scale(' + (.97 + .03 * k) + ')'; });
      var g = eo((t - (n * BEAT + 420)) / 520); // others fade, last frame centres and grows
      ims.forEach(function (c, i) { if (i < n - 1) c.style.opacity = Math.min(+c.style.opacity, 1 - g); });
      if (g > 0) ims[n - 1].style.transform = 'translate(calc(' + (-g) + ' * (100% + 10px)), calc(' + (-g) + ' * (100% + 10px))) scale(' + (1 + .5 * g) + ')';
      box.querySelector('.dkm__sc').style.opacity = 1 - g;
      return;
    }
    var k = t < START ? 0 : Math.min(n - 1, Math.floor((t - START) / BEAT) + 1);
    if (V === 'a') k = t < START ? 0 : Math.min(n - 1, Math.floor((t - START) / BEAT));
    for (var i = 0; i < n; i++) {
      var s = V === 'a' ? START + (i - 1) * BEAT : START + (i - 1) * BEAT, fade = V === 'a' ? 300 : 70;
      var on = i === 0 ? 1 : cl((t - s - (V === 'a' ? BEAT : 0)) / fade);
      if (V === 'a') on = i === 0 ? 1 : cl((t - START - (i - 1) * BEAT) / fade);
      ims[i].style.opacity = i > k ? 0 : on;
      if (V === 'a') ims[i].style.filter = 'blur(' + (6 * (1 - on)) + 'px)';
      ims[i].style.transform = 'scale(' + (1.05 - .05 * eo((t - s) / (V === 'a' ? 1100 : 500))) + ')';
    }
    if (cap && k !== shown) { shown = k; cap.textContent = V === 'a' ? ('0' + (k + 1) + ' / 0' + n + '   ' + DAY[k][1]) : DAY[k][1]; }
    if (V === 'a') extra.print.style.opacity = eo(t / 420), extra.print.style.transform = 'translateY(' + (14 * (1 - eo(t / 600))) + 'px)';
    if (V === 'b') {
      var a1 = eo(t / 620), a2 = eo((t - 180) / 620), pi = eo((t - 650) / 600);
      extra.h.style.transform = 'translateY(' + (105 * (1 - a1)) + '%)'; extra.p.style.transform = 'translateY(' + (105 * (1 - a2)) + '%)';
      extra.print.style.opacity = pi; extra.print.style.transform = 'translateY(' + (40 * (1 - pi)) + 'px)';
    }
    if (V === 'd') {
      var tin = eo(t / 450), mk = cl((t - START + 120) / 200);
      extra.tile.style.transform = 'scale(' + (.85 + .15 * tin) + ')'; extra.tile.style.opacity = tin;
      extra.mark.style.opacity = 1 - mk; ph.style.opacity = mk; extra.tc.style.opacity = eo((t - 250) / 400);
    }
  }
  if (FZ >= 0) { var go0 = function () { draw(FZ); }; Promise.all(ims.map(function (m) { var i = m.tagName === 'IMG' ? m : m.firstChild; return i.decode().catch(function () {}); })).then(go0); return; }
  var t0 = 0, ended = false;
  function end() {
    ended = true; root.classList.remove('dk-intro');
    var hero = document.querySelector('.hero__slide.is-active .hero__img'); if (!hero || !hero.offsetWidth) { box.remove(); return; }
    var a = ph.getBoundingClientRect(), b = hero.getBoundingClientRect(), full = new Image(); full.className = 'dki__full'; full.src = hero.currentSrc || hero.src;
    var px = function (r, rad) { return { left: r.left + 'px', top: r.top + 'px', width: r.width + 'px', height: r.height + 'px', borderRadius: rad }; };
    box.appendChild(full);
    full.animate([px(a, V === 'd' ? '22px' : '0px'), px(b, '12px')], { duration: OPEN, easing: 'cubic-bezier(.65,0,.35,1)', fill: 'forwards' });
    [].forEach.call(box.children, function (c) { if (c !== full) c.animate([{ opacity: getComputedStyle(c).opacity }, { opacity: 0 }], { duration: OPEN * .4, fill: 'forwards' }); });
    box.animate([{ backgroundColor: '#fff' }, { backgroundColor: 'rgba(255,255,255,0)' }], { duration: 420, delay: OPEN * .58, fill: 'both' });
    setTimeout(function () { full.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 220, fill: 'forwards' }).onfinish = function () { box.remove(); }; }, OPEN + 320);
  }
  function frame(now) { if (!t0) t0 = now; var t = now - t0; draw(t); if (t >= STOP) return end(); requestAnimationFrame(frame); }
  Promise.all(ims.map(function (m) { var i = m.tagName === 'IMG' ? m : m.firstChild; return i.decode().catch(function () {}); })).then(function () { requestAnimationFrame(frame); });
})();

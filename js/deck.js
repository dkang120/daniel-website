/* Values deck (2026-12-19). The 12 values become one stack of cards: tap, swipe, the arrow keys or the buttons send the
   top card to the back (or bring the last one back). Without JS the page stays the card grid. */
(function () {
  var ol = document.querySelector('.ey-cv .cv'), ctl = document.querySelector('.cvx__ctl');
  if (!ol || !ctl) return;
  var cards = [].slice.call(ol.children), n = cards.length; if (n < 2) return;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var order = cards.map(function (c, i) { return i; }), busy = false, OUT = 460;
  var now = ctl.querySelector('.cvx__now'), ticksBox = ctl.querySelector('.cvx__ticks');
  var cm = (location.search.match(/[?&]card=(\w+)/) || [])[1]; if (cm) ol.setAttribute('data-card', cm);
  document.documentElement.classList.add('cv-deck'); ol.classList.add('is-deck'); ctl.hidden = false;
  ol.setAttribute('aria-roledescription', 'card stack');
  var ticks = cards.map(function (c, i) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'cvx__t';
    b.setAttribute('aria-label', 'value ' + (i + 1)); b.addEventListener('click', function () { jump(i); });
    ticksBox.appendChild(b); return b;
  });
  function pad(i) { return (i < 9 ? '0' : '') + (i + 1); }
  function pos(k) { /* where the card k places down the stack sits */
    var d = Math.min(k, 3);
    return { t: 'translate3d(0,' + d * 14 + 'px,0) scale(' + (1 - d * 0.04) + ')', o: k > 3 ? 0 : 1 };
  }
  function lay() {
    order.forEach(function (ci, k) {
      var c = cards[ci], p = pos(k);
      c.style.setProperty('--t', p.t); c.style.setProperty('--o', p.o); c.style.zIndex = n - k;
      c.style.setProperty('--k', Math.min(k, 3));
      c.classList.toggle('is-top', k === 0); c.setAttribute('aria-hidden', k === 0 ? 'false' : 'true');
    });
    var top = order[0]; now.textContent = pad(top);
    ticks.forEach(function (t, i) { t.classList.toggle('on', i === top); });
  }
  function snap(c, t, o) { c.classList.add('no-tr'); c.style.setProperty('--t', t); c.style.setProperty('--o', o); void c.offsetWidth; c.classList.remove('no-tr'); }
  function next(dir, from) { /* dir 1: fly right, -1: fly left */
    if (busy) return; busy = true;
    var ci = order.shift(), c = cards[ci]; order.push(ci);
    if (from) snap(c, from, 1);
    c.style.zIndex = n + 1; c.classList.add('is-out'); c.classList.remove('is-top'); c.setAttribute('aria-hidden', 'true');
    cards[order[0]].classList.add('is-top'); cards[order[0]].setAttribute('aria-hidden', 'false');
    c.style.setProperty('--t', 'translate3d(' + (dir < 0 ? -118 : 118) + '%,' + '-4%,0) rotate(' + (dir < 0 ? -9 : 9) + 'deg)');
    c.style.setProperty('--o', 0);
    order.slice(0, -1).forEach(function (cj, k) { var p = pos(k), e = cards[cj]; e.style.setProperty('--t', p.t); e.style.setProperty('--o', p.o); e.style.setProperty('--k', Math.min(k, 3)); e.style.zIndex = n - k; });
    var top = order[0]; now.textContent = pad(top); ticks.forEach(function (t, i) { t.classList.toggle('on', i === top); });
    setTimeout(function () { var p = pos(n - 1); c.classList.remove('is-out'); snap(c, p.t, p.o); lay(); busy = false; }, reduce ? 0 : OUT);
  }
  function prev() {
    if (busy) return; busy = true;
    var ci = order.pop(), c = cards[ci]; order.unshift(ci);
    snap(c, 'translate3d(-118%,-4%,0) rotate(-9deg)', 0); c.style.zIndex = n + 1;
    lay(); setTimeout(function () { busy = false; }, reduce ? 0 : OUT);
  }
  function jump(i) {
    if (busy || order[0] === i) return;
    while (order[0] !== i) order.push(order.shift());
    busy = true; lay(); setTimeout(function () { busy = false; }, reduce ? 0 : OUT);
  }
  function shuffle() {
    if (busy) return; busy = true;
    for (var i = order.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = order[i]; order[i] = order[j]; order[j] = x; }
    if (reduce) { lay(); busy = false; return; }
    order.slice(0, 4).forEach(function (ci, k) { var c = cards[ci];
      c.style.setProperty('--t', 'translate3d(' + ((k % 2 ? 1 : -1) * (8 + k * 6)) + '%,' + (-2 - k) + '%,0) rotate(' + ((k % 2 ? 1 : -1) * (4 + k * 2)) + 'deg)'); });
    setTimeout(function () { lay(); setTimeout(function () { busy = false; }, OUT); }, 260);
  }
  /* drag / swipe the top card; a short tap sends it to the back */
  var sx = 0, sy = 0, dx = 0, drag = null, moved = false;
  ol.addEventListener('pointerdown', function (e) {
    var c = e.target.closest('li'); if (!c || !c.classList.contains('is-top') || busy || e.button > 0) return;
    drag = c; sx = e.clientX; sy = e.clientY; dx = 0; moved = false; c.setPointerCapture(e.pointerId); c.classList.add('no-tr');
  });
  ol.addEventListener('pointermove', function (e) {
    if (!drag) return; dx = e.clientX - sx; var dy = e.clientY - sy;
    if (!moved && Math.abs(dx) < 6) return;
    if (!moved && Math.abs(dy) > Math.abs(dx)) { drag.classList.remove('no-tr'); drag = null; return; }
    moved = true; drag.style.setProperty('--t', 'translate3d(' + dx + 'px,0,0) rotate(' + dx * 0.035 + 'deg)');
  });
  function end() {
    if (!drag) return; var c = drag; drag = null; c.classList.remove('no-tr');
    if (!moved) { next(1); return; }
    if (Math.abs(dx) > Math.min(110, c.offsetWidth * 0.22)) next(dx < 0 ? -1 : 1);
    else c.style.setProperty('--t', pos(0).t);
  }
  ol.addEventListener('click', function (e) { var c = e.target.closest('li'); if (c && !c.classList.contains('is-top') && !busy && ol.getAttribute('data-card')) jump(cards.indexOf(c)); });
  ol.addEventListener('pointerup', end); ol.addEventListener('pointercancel', end);
  ctl.addEventListener('click', function (e) {
    var b = e.target.closest('[data-go]'); if (!b) return; var g = b.getAttribute('data-go');
    if (g === 'shuffle') shuffle(); else if (g === '1') next(1); else prev();
  });
  addEventListener('keydown', function (e) {
    if (e.altKey || e.metaKey || e.ctrlKey || /input|textarea|select/i.test((e.target.tagName || ''))) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); next(1); } else if (e.key === 'ArrowLeft') { e.preventDefault(); prev(); }
  });
  lay();
})();

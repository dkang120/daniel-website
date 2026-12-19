/* Values flashcards (2026-12-19), laid out like a study flashcard view: one wide card, click / tap / space flips it
   (front: the word, back: the full value), arrows or swipe move between the 12. Without JS the card grid shows. */
(function () {
  var ol = document.querySelector('.ey-cv .cv'), box = document.querySelector('.fcx'); if (!ol || !box) return;
  var items = [].slice.call(ol.children).map(function (li) {
    return { n: li.querySelector('.cv__n').textContent, k: li.getAttribute('data-key') || '', t: li.querySelector('p').textContent };
  });
  var N = items.length; if (N < 2) return;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, i = 0, flipped = false, busy = false;
  var touch = matchMedia('(hover: none), (max-width: 1007px)').matches;
  var wrap = document.createElement('div'); wrap.className = 'fc';
  wrap.innerHTML =
    '<div class="fc__stage"><button type="button" class="fc__card" aria-label="Flip card">' +
      '<span class="fc__face fc__face--a"><span class="lbl fc__n"></span><span class="fc__k"></span><span class="lbl fc__tip">' + (touch ? 'tap to flip' : 'click or press space to flip') + '</span></span>' +
      '<span class="fc__face fc__face--b"><span class="lbl fc__n"></span><span class="fc__t"></span><span class="lbl fc__tip">' + (touch ? 'tap to flip back' : 'click to flip back') + '</span></span>' +
    '</button></div>' +
    '<div class="fc__bar"><span class="fc__fill"></span></div>' +
    '<div class="fc__ctl">' +
      '<button type="button" class="fc__b fc__shuf lbl">shuffle</button>' +
      '<div class="fc__nav"><button type="button" class="fc__arrow" data-go="-1" aria-label="Previous value">←</button>' +
      '<span class="lbl fc__count" aria-live="polite"></span>' +
      '<button type="button" class="fc__arrow" data-go="1" aria-label="Next value">→</button></div>' +
      '<span class="lbl fc__keys">' + (touch ? 'swipe for the next one' : '← → to move') + '</span>' +
    '</div>';
  ol.after(wrap); document.documentElement.classList.add('cv-fc');
  var card = wrap.querySelector('.fc__card'), stage = wrap.querySelector('.fc__stage');
  var order = items.map(function (x, j) { return j; });
  function fill() {
    var it = items[order[i]];
    [].forEach.call(card.querySelectorAll('.fc__n'), function (e) { e.textContent = it.n; });
    card.querySelector('.fc__k').textContent = it.k; card.querySelector('.fc__t').textContent = it.t;
    wrap.querySelector('.fc__count').textContent = (i + 1) + ' / ' + N;
    wrap.querySelector('.fc__fill').style.transform = 'scaleX(' + (i + 1) / N + ')';
  }
  function flip(to) { flipped = typeof to === 'boolean' ? to : !flipped; card.classList.toggle('is-flipped', flipped); card.setAttribute('aria-label', flipped ? 'Flip back' : 'Flip card'); }
  function go(d) {
    if (busy) return; var j = i + d; if (j < 0 || j >= N) { stage.classList.remove('fc--nudge'); void stage.offsetWidth; stage.classList.add('fc--nudge'); return; }
    if (reduce) { i = j; flip(false); fill(); return; }
    busy = true; stage.classList.add(d > 0 ? 'fc--out-l' : 'fc--out-r');
    setTimeout(function () {
      i = j; card.classList.add('no-tr'); flip(false); fill(); void card.offsetWidth; card.classList.remove('no-tr');
      stage.classList.remove('fc--out-l', 'fc--out-r'); stage.classList.add(d > 0 ? 'fc--in-r' : 'fc--in-l'); void stage.offsetWidth;
      stage.classList.remove('fc--in-r', 'fc--in-l'); setTimeout(function () { busy = false; }, 260);
    }, 200);
  }
  function shuffle() {
    for (var a = order.length - 1; a > 0; a--) { var b = Math.floor(Math.random() * (a + 1)), x = order[a]; order[a] = order[b]; order[b] = x; }
    i = 0; flip(false); stage.classList.add('fc--out-l');
    setTimeout(function () { fill(); stage.classList.remove('fc--out-l'); stage.classList.add('fc--in-r'); void stage.offsetWidth; stage.classList.remove('fc--in-r'); }, reduce ? 0 : 200);
  }
  /* tap flips; a sideways swipe moves */
  var sx = 0, sy = 0, swiped = false;
  card.addEventListener('pointerdown', function (e) { sx = e.clientX; sy = e.clientY; swiped = false; });
  card.addEventListener('pointerup', function (e) { var dx = e.clientX - sx, dy = e.clientY - sy;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) { swiped = true; go(dx < 0 ? 1 : -1); } });
  card.addEventListener('click', function () { if (swiped) { swiped = false; return; } flip(); });
  wrap.addEventListener('click', function (e) { var b = e.target.closest('[data-go]'); if (b) go(+b.getAttribute('data-go')); });
  wrap.querySelector('.fc__shuf').addEventListener('click', shuffle);
  addEventListener('keydown', function (e) {
    if (e.altKey || e.metaKey || e.ctrlKey || /input|textarea|select/i.test(e.target.tagName || '')) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    else if (e.key === ' ' && !(e.target.closest && e.target.closest('a,button,[contenteditable]'))) { e.preventDefault(); flip(); }
  });
  fill();
})();

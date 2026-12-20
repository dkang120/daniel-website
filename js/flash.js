/* Values flashcards (2026-12-19), laid out like a study flashcard view: one wide black card with the full value;
   arrows, a click / tap or a swipe move between the 12. Without JS the card grid shows. */
(function () {
  var ol = document.querySelector('.ey-cv .cv'), box = document.querySelector('.fcx'); if (!ol || !box) return;
  var items = [].slice.call(ol.children).map(function (li) {
    return { n: li.querySelector('.cv__n').textContent, k: li.getAttribute('data-key') || '', t: li.querySelector('p').textContent };
  });
  var N = items.length; if (N < 2) return;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches, i = 0, busy = false;
  var touch = matchMedia('(hover: none), (max-width: 1007px)').matches;
  var wrap = document.createElement('div'); wrap.className = 'fc';
  wrap.innerHTML =
    '<div class="fc__stage"><div class="fc__card" role="group" aria-roledescription="flashcard">' +
      '<span class="fc__face fc__face--b"><span class="lbl fc__n"></span><span class="fc__t" aria-live="polite"></span></span>' +
    '</div></div>' +
    '<div class="fc__bar"><span class="fc__fill"></span></div>' +
    '<div class="fc__ctl">' +
      '<button type="button" class="fc__b fc__shuf lbl">shuffle</button>' +
      '<div class="fc__nav"><button type="button" class="fc__arrow" data-go="-1" aria-label="Previous value">←</button>' +
      '<span class="lbl fc__count" aria-live="polite"></span>' +
      '<button type="button" class="fc__arrow" data-go="1" aria-label="Next value">→</button></div>' +
      '<span class="lbl fc__keys">' + (touch ? 'swipe for the next one' : 'click or use ← →') + '</span>' +
    '</div>';
  ol.after(wrap); document.documentElement.classList.add('cv-fc');
  /* index of all 12 beside the card (desktop); a click jumps to that value */
  var ix = document.createElement('ol'); ix.className = 'fc-ix'; ix.setAttribute('aria-label', 'All values');
  ix.innerHTML = items.map(function (x, j) {
    return '<li><button type="button" class="fc-ix__b" data-ix="' + j + '"><span class="lbl fc-ix__n">' + x.n + '</span><span class="fc-ix__t">' + x.t.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span></button></li>';
  }).join('');
  wrap.after(ix);
  var card = wrap.querySelector('.fc__card'), stage = wrap.querySelector('.fc__stage');
  var order = items.map(function (x, j) { return j; });
  function fill() {
    var it = items[order[i]];
    [].forEach.call(card.querySelectorAll('.fc__n'), function (e) { e.textContent = it.n; });
    card.querySelector('.fc__t').textContent = it.t;
    wrap.querySelector('.fc__count').textContent = (i + 1) + ' / ' + N;
    wrap.querySelector('.fc__fill').style.transform = 'scaleX(' + (i + 1) / N + ')';
    [].forEach.call(ix.querySelectorAll('.fc-ix__b'), function (b) { var on = +b.getAttribute('data-ix') === order[i]; b.classList.toggle('is-on', on); b.setAttribute('aria-current', on ? 'true' : 'false'); });
  }
  function go(d) {
    if (busy) return; var j = i + d; if (j < 0 || j >= N) { stage.classList.remove('fc--nudge'); void stage.offsetWidth; stage.classList.add('fc--nudge'); return; }
    if (reduce) { i = j; fill(); return; }
    busy = true; stage.classList.add(d > 0 ? 'fc--out-l' : 'fc--out-r');
    setTimeout(function () {
      i = j; fill();
      stage.classList.remove('fc--out-l', 'fc--out-r'); stage.classList.add(d > 0 ? 'fc--in-r' : 'fc--in-l'); void stage.offsetWidth;
      stage.classList.remove('fc--in-r', 'fc--in-l'); setTimeout(function () { busy = false; }, 260);
    }, 200);
  }
  function shuffle() {
    for (var a = order.length - 1; a > 0; a--) { var b = Math.floor(Math.random() * (a + 1)), x = order[a]; order[a] = order[b]; order[b] = x; }
    i = 0; stage.classList.add('fc--out-l');
    setTimeout(function () { fill(); stage.classList.remove('fc--out-l'); stage.classList.add('fc--in-r'); void stage.offsetWidth; stage.classList.remove('fc--in-r'); }, reduce ? 0 : 200);
  }
  /* tap flips; a sideways swipe moves */
  var sx = 0, sy = 0, swiped = false;
  card.addEventListener('pointerdown', function (e) { sx = e.clientX; sy = e.clientY; swiped = false; });
  card.addEventListener('pointerup', function (e) { var dx = e.clientX - sx, dy = e.clientY - sy;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) { swiped = true; go(dx < 0 ? 1 : -1); } });
  card.addEventListener('click', function () { if (swiped) { swiped = false; return; } go(i < N - 1 ? 1 : -(N - 1)); });
  wrap.addEventListener('click', function (e) { var b = e.target.closest('[data-go]'); if (b) go(+b.getAttribute('data-go')); });
  wrap.querySelector('.fc__shuf').addEventListener('click', shuffle);
  ix.addEventListener('click', function (e) { var b = e.target.closest('[data-ix]'); if (!b) return; var j = order.indexOf(+b.getAttribute('data-ix')); if (j !== i) go(j - i); });
  addEventListener('keydown', function (e) {
    if (e.altKey || e.metaKey || e.ctrlKey || /input|textarea|select/i.test(e.target.tagName || '')) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
  });
  fill();
})();

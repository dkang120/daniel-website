/* PARKED 2026-12-23: not loaded anywhere. To bring it back, revert the commit "Take the photo intro off Home".
   Home intro: a contact sheet (2026-12-19). Nine photos fill a 3×3 sheet, the rest fade, the last one (Uji) moves to the
   centre and opens into the hero photo. About 3s plus a 0.8s opening (slowed 2026-12-23, was 1.2s + 0.5s), once per session, only on a fresh landing (the head snippet adds
   html.dk-intro; ?intro=1 forces it), skippable, off for reduced motion, bails out on slow connections. */
(function () {
  var root = document.documentElement;
  if (!root.classList.contains('dk-intro')) return;
  try { sessionStorage.setItem('dk_intro', '1'); } catch (e) {}

  // order (2026-12-23): the solo bridge photo sits in the middle, photos with Daniel down the centre column; Uji stays last (it opens into the hero)
  var DAY = [
    ['cafe', 'café hopping'],
    ['nara', 'nara'],
    ['sf', 'san francisco'],
    ['ramallah', 'ramallah'],
    ['bridge', 'uji'],
    ['mirror', 'seoul'],
    ['dusk', 'jerusalem'],
    ['river', 'han river'],
    ['uji', 'uji']
  ];
  var n = DAY.length, BEAT = 150, FILL = 480, FULL = (n - 1) * BEAT + FILL, // 1680: sheet is full
      FADE0 = FULL + 380, FADE = 420, MOVE0 = FADE0 + 120, MOVE = 680, STOP = MOVE0 + MOVE + 120, OPEN = 760; // STOP 2980

  var box = document.createElement('div');
  box.className = 'dki'; box.setAttribute('aria-hidden', 'true');
  box.innerHTML = '<div class="dki__sheet"></div><p class="dki__cap"><b>daniel kang</b><span></span></p>';
  var sheet = box.firstChild, cap = box.lastChild, place = cap.lastChild;
  var cells = DAY.map(function (d) {
    var c = document.createElement('div'); c.className = 'dki__cell';
    var m = new Image(); m.alt = ''; m.decoding = 'async'; m.src = 'images/intro/day-' + d[0] + '.webp?v=3';
    c.appendChild(m); sheet.appendChild(c); return c;
  });
  var last = cells[n - 1];
  var skip = document.createElement('button');
  skip.type = 'button'; skip.className = 'dki__skip'; skip.textContent = 'Skip intro';
  document.body.append(box, skip);
  var regions = [].slice.call(document.querySelectorAll('header, main, footer, .skip-link'));
  regions.forEach(function (r) { r.inert = true; });

  var ended = false, raf = 0, t0 = 0, shown = -1;
  function cl(x) { return Math.min(1, Math.max(0, x)); }
  function eo(x) { x = cl(x); return 1 - Math.pow(1 - x, 3); }
  function eio(x) { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }

  function cleanup() { box.remove(); skip.remove(); document.removeEventListener('keydown', onKey); }

  function end(instant) {
    if (ended) return;
    ended = true; cancelAnimationFrame(raf);
    var refocus = document.activeElement === skip;
    skip.style.display = 'none';
    root.classList.remove('dk-intro');
    regions.forEach(function (r) { r.inert = false; });
    if (refocus) { var s = document.querySelector('.skip-link'); if (s) s.focus(); }
    var hero = document.querySelector('.hero__slide.is-active .hero__img');
    if (instant || !hero) { cleanup(); return; }
    if (!hero.offsetWidth) { box.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 420, fill: 'forwards' }).onfinish = cleanup; return; }

    // the centred Uji frame opens into the hero photo
    var a = last.getBoundingClientRect(), b = hero.getBoundingClientRect(), full = new Image(), ease = 'cubic-bezier(.65,0,.35,1)';
    full.className = 'dki__full'; full.alt = ''; full.src = hero.currentSrc || hero.src;
    var px = function (r, pos, rad) { return { left: r.left + 'px', top: r.top + 'px', width: r.width + 'px', height: r.height + 'px', objectPosition: pos, borderRadius: rad }; };
    var go = function () {
      box.appendChild(full);
      full.animate([px(a, '50% 62%', '0px'), px(b, getComputedStyle(hero).objectPosition, '12px')], { duration: OPEN, easing: ease, fill: 'forwards' });
      sheet.animate([{ opacity: 1 }, { opacity: 0 }], { duration: OPEN * .3, fill: 'forwards' });
      box.animate([{ backgroundColor: 'rgba(252,252,251,1)' }, { backgroundColor: 'rgba(252,252,251,0)' }], { duration: 420, delay: OPEN * .58, fill: 'both' });
      setTimeout(function () { full.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 180, fill: 'forwards' }).onfinish = cleanup; }, OPEN + 160);
    };
    (full.decode ? full.decode().catch(function () {}) : Promise.resolve()).then(go);
  }

  function frame(now) {
    if (ended) return;
    if (!t0) t0 = now;
    var t = now - t0, f = eo((t - FADE0) / FADE), g = eio((t - MOVE0) / MOVE);
    var k = Math.min(n - 1, Math.max(0, Math.floor(t / BEAT)));
    if (k !== shown) { shown = k; place.textContent = DAY[k][1]; }
    for (var i = 0; i < n; i++) {
      var p = eo((t - i * BEAT) / FILL), c = cells[i];
      if (i < n - 1) {
        c.style.opacity = p * (1 - f);
        c.style.transform = 'translateY(' + (10 * (1 - p)) + 'px) scale(' + (.97 + .03 * p) + ')';
      } else {
        c.style.opacity = p;
        c.style.transform = 'translate(calc(' + (-g) + ' * (100% + var(--gap))), calc(' + (-g) + ' * (100% + var(--gap)))) ' +
          'translateY(' + (10 * (1 - p)) + 'px) scale(' + ((.97 + .03 * p) * (1 + .6 * g)) + ')';
      }
    }
    cap.style.opacity = 1 - f;
    if (t >= STOP) { end(false); return; }
    raf = requestAnimationFrame(frame);
  }

  function skipIt() {
    try { if (window.posthog && posthog.capture) posthog.capture('home_intro_skipped'); } catch (e) {}
    end(true);
  }
  function onKey(e) {
    if (e.key === 'Escape' || (e.target === document.body && (e.key === 'Enter' || e.key === ' '))) { e.preventDefault(); skipIt(); }
  }
  skip.addEventListener('click', skipIt);
  document.addEventListener('keydown', onKey);

  // wait for the photos (max 0.9s); on a slow connection go straight to the site
  var slow = setTimeout(function () { end(true); }, 900);
  Promise.all(cells.map(function (c) { return c.firstChild.decode(); })).then(function () {
    clearTimeout(slow);
    if (ended) return;
    raf = requestAnimationFrame(frame);
  }, function () { clearTimeout(slow); end(true); });
  // safety net: never leave the page covered
  setTimeout(function () { if (!ended) end(true); }, 7000);
})();

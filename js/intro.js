/* Home intro: one print, a day in photos (2026-12-16). The print stays still while the photo inside changes, morning to
   night, then the last one (Uji) opens into the hero photo. About 3.6s, once per session, only on a fresh landing (the head
   snippet adds html.dk-intro), skippable, off for reduced motion, bails out on slow connections. */
(function () {
  var root = document.documentElement;
  if (!root.classList.contains('dk-intro') || /[?&]iv=/.test(location.search)) return;
  try { sessionStorage.setItem('dk_intro', '1'); } catch (e) {}

  var DAY = [
    ['cafe', 'café hopping'],
    ['nara', 'nara'],
    ['bridge', 'uji'],
    ['sf', 'san francisco'],
    ['sunset', 'jerusalem'],
    ['dusk', 'jerusalem'],
    ['mirror', 'seoul'],
    ['river', 'han river'],
    ['uji', 'uji']
  ];
  var FIRST = 320, BEAT = 300, HOLD = 450, OPEN = 720, n = DAY.length, stop = FIRST + (n - 2) * BEAT + HOLD;

  var box = document.createElement('div');
  box.className = 'dki'; box.setAttribute('aria-hidden', 'true');
  box.innerHTML = '<div class="dki__print"><div class="dki__ph"></div><p class="dki__cap"><b>daniel kang</b><span></span></p></div>';
  var print = box.firstChild, ph = print.firstChild, place = box.querySelector('.dki__cap span');
  var ims = DAY.map(function (d) {
    var m = new Image(); m.alt = ''; m.decoding = 'async'; m.src = 'images/intro/day-' + d[0] + '.webp?v=2'; ph.appendChild(m); return m;
  });
  place.textContent = DAY[0][1];
  var skip = document.createElement('button');
  skip.type = 'button'; skip.className = 'dki__skip'; skip.textContent = 'Skip intro';
  document.body.append(box, skip);
  var regions = [].slice.call(document.querySelectorAll('header, main, footer, .skip-link'));
  regions.forEach(function (r) { r.inert = true; });

  var ended = false, raf = 0, t0 = 0, shown = 0;
  function cl(x) { return Math.min(1, Math.max(0, x)); }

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

    // the last photo slides out of the print and becomes the hero photo
    var a = ph.getBoundingClientRect(), b = hero.getBoundingClientRect(), full = new Image(), ease = 'cubic-bezier(.65,0,.35,1)';
    full.className = 'dki__full'; full.alt = ''; full.src = hero.currentSrc || hero.src;
    var px = function (r, pos, rad) { return { left: r.left + 'px', top: r.top + 'px', width: r.width + 'px', height: r.height + 'px', objectPosition: pos, borderRadius: rad }; };
    var go = function () {
      box.appendChild(full);
      full.animate([px(a, '50% 62%', '0px'), px(b, getComputedStyle(hero).objectPosition, '12px')], { duration: OPEN, easing: ease, fill: 'forwards' });
      print.animate([{ opacity: 1 }, { opacity: 0 }], { duration: OPEN * .4, fill: 'forwards' });
      box.animate([{ backgroundColor: 'rgba(255,255,255,1)' }, { backgroundColor: 'rgba(255,255,255,0)' }], { duration: 420, delay: OPEN * .58, fill: 'both' });
      setTimeout(function () { full.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 220, fill: 'forwards' }).onfinish = cleanup; }, OPEN + 320);
    };
    (full.decode ? full.decode().catch(function () {}) : Promise.resolve()).then(go);
  }

  function frame(now) {
    if (ended) return;
    if (!t0) t0 = now;
    var t = now - t0, k = t < FIRST ? 0 : Math.min(n - 1, 1 + Math.floor((t - FIRST) / BEAT));
    if (k !== shown) { shown = k; place.textContent = DAY[k][1]; }
    for (var i = Math.max(0, k - 1); i <= k; i++) {
      var s = i ? FIRST + (i - 1) * BEAT : 0, last = i === n - 1;
      ims[i].style.opacity = i ? cl((t - s) / 80) : 1;
      ims[i].style.transform = 'scale(' + (last ? 1.02 - .02 * cl((t - s) / HOLD) : 1.03 - .02 * cl((t - s) / 400)) + ')';
    }
    if (t >= stop) { end(false); return; }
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

  // wait for the photos (max 2s); on a slow connection go straight to the site
  var slow = setTimeout(function () { end(true); }, 2000);
  Promise.all(ims.map(function (m) { return m.decode(); })).then(function () {
    clearTimeout(slow);
    if (ended) return;
    print.classList.add('is-in'); raf = requestAnimationFrame(frame);
  }, function () { clearTimeout(slow); end(true); });
  // safety net: never leave the page covered
  setTimeout(function () { if (!ended) end(true); }, 7000);
})();

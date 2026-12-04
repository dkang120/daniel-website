/* Home intro: summer-'16 photocard drop. Real photos slam down as prints (bam bam bam), the last one (Uji)
   lands centre and opens into the hero. Once per session, only on a fresh landing (head snippet adds
   html.dk-intro), skippable, off for reduced motion, bails out on slow connections. */
(function () {
  var root = document.documentElement;
  if (!root.classList.contains('dk-intro')) return;
  try { sessionStorage.setItem('dk_intro', '1'); } catch (e) {}

  var CARDS = [
    ['01-hero-3', 'seoul', 'poly'],
    ['02-life-han-river', 'han river', 'print'],
    ['03-hero-5', 'san francisco', 'print'],
    ['04-life-osaka-street', 'osaka', 'print'],
    ['05-life-yummy-matcha', 'matcha run', 'poly'],
    ['06-hero-6', 'seoul', 'print'],
    ['07-life-cafe-hopping', 'café hopping', 'poly'],
    ['08-hero-1', 'nara', 'print'],
    ['09-life-olives', 'olives', 'print'],
    ['10-hero-4', 'jerusalem', 'poly'],
    ['11-hero-2', 'uji', 'print']
  ];
  // the last print is whichever photo the hero opens on (main.js: Uji before noon, the Seoul fitting room after)
  if (root.dataset.openingPhoto === '3') { var uji = CARDS.pop(), seoul = CARDS.shift(); CARDS.unshift(uji); CARDS.push(seoul); }
  var STAMPS = ["'16 6 18", "'16 7 04", "'16 7 22", "'16 8 09"];
  var GAPS = [360, 300, 250, 210, 180, 160, 140, 130, 120, 460];

  var vw = innerWidth, vh = innerHeight, mob = vw < 1008;
  var box = document.createElement('div');
  box.className = 'dki';
  box.setAttribute('aria-hidden', 'true');
  var pile = document.createElement('div');
  pile.className = 'dki__pile';
  box.appendChild(pile);
  // headline + proof stay readable while the prints land (the real, accessible copy is in the hero)
  var hl = document.createElement('div');
  hl.className = 'dki__hl';
  hl.innerHTML = '<p class="dki__hl-h">daniel kang. social media marketer who can close.</p><p class="dki__hl-p">155K+ views · 1,000+ members · 60% tours closed</p>';
  box.appendChild(hl);
  var skip = document.createElement('button');
  skip.type = 'button';
  skip.className = 'dki__skip';
  skip.textContent = 'Skip intro';
  document.body.appendChild(box);
  document.body.appendChild(skip);
  var regions = document.querySelectorAll('header, main, footer, .skip-link');
  regions.forEach(function (region) { region.inert = true; });

  var timers = [], ended = false;
  function rnd(a, b) { return a + Math.random() * (b - a); }

  var els = CARDS.map(function (c, i) {
    var last = i === CARDS.length - 1;
    var el = document.createElement('div');
    el.className = 'dki__card dki__card--' + c[2];
    var img = new Image();
    img.alt = '';
    img.decoding = 'async';
    img.src = 'images/intro/' + c[0] + '.webp';
    var ph = document.createElement('div');
    ph.className = 'dki__ph';
    ph.appendChild(img);
    el.appendChild(ph);
    if (c[2] === 'poly') { var cap = document.createElement('div'); cap.className = 'dki__cap'; cap.textContent = c[1]; el.appendChild(cap); }
    else if (i % 2 === 0) { var st = document.createElement('div'); st.className = 'dki__stamp'; st.textContent = STAMPS[i % 4]; el.appendChild(st); }
    if (i === 2 || i === 6) { var tp = document.createElement('div'); tp.className = 'dki__tape'; el.appendChild(tp); }
    pile.appendChild(el);
    el._img = img;
    el._last = last;
    return el;
  });

  function size(el, i) {
    var img = el._img, land = img.naturalWidth > img.naturalHeight;
    var w = mob ? (land ? vw * .66 : vw * .48) : (land ? Math.min(380, vw * .26) : Math.min(270, vw * .18));
    if (el._last) w = mob ? vw * .56 : Math.min(300, vw * .2);
    el.style.width = w + 'px';
    el._x = el._last ? 0 : rnd(-.3, .3) * (mob ? vw * .5 : vw * .9);
    el._y = el._last ? 0 : rnd(-.3, .3) * (mob ? vh * .7 : vh * .7);
    el._r = el._last ? 0 : rnd(-15, 15);
  }

  function bam(el) {
    var base = 'translate(-50%,-50%) translate(' + el._x + 'px,' + el._y + 'px)', r = el._r;
    el.animate([
      { opacity: 0, transform: base + ' translateY(-30px) rotate(' + r * 1.8 + 'deg) scale(1.9)', filter: 'blur(3px)' },
      { opacity: 1, offset: .55, transform: base + ' rotate(' + r * .9 + 'deg) scale(.96)', filter: 'blur(0)' },
      { opacity: 1, offset: .8, transform: base + ' rotate(' + r + 'deg) scale(1.015)', filter: 'blur(0)' },
      { opacity: 1, transform: base + ' rotate(' + r + 'deg) scale(1)', filter: 'blur(0)' }
    ], { duration: 230, easing: 'cubic-bezier(.2,.8,.25,1)', fill: 'forwards' });
    timers.push(setTimeout(function () {
      var k = el._last ? 9 : 5;
      pile.animate([{ transform: 'none' }, { transform: 'translate(' + k + 'px,' + (-k * .6) + 'px)' }, { transform: 'translate(' + (-k * .7) + 'px,' + (k * .5) + 'px)' }, { transform: 'translate(' + (k * .3) + 'px,0)' }, { transform: 'none' }], { duration: 130 });
    }, 120));
  }

  function cleanup() {
    timers.forEach(clearTimeout);
    if (box.parentNode) box.parentNode.removeChild(box);
    if (skip.parentNode) skip.parentNode.removeChild(skip);
    document.removeEventListener('keydown', onKey);
  }

  function end(instant) {
    if (ended) return;
    ended = true;
    timers.forEach(clearTimeout);
    var restoreFocus = document.activeElement === skip;
    skip.style.display = 'none';
    root.classList.remove('dk-intro');
    regions.forEach(function (region) { region.inert = false; });
    if (restoreFocus) document.querySelector('.skip-link')?.focus();
    if (instant) { cleanup(); return; }

    // the last print opens up into the real hero photo
    var heroImg = document.querySelector('.hero__slide.is-active .hero__img') || document.querySelector('.hero__slide .hero__img');
    var full = document.createElement('img');
    full.className = 'dki__full';
    full.alt = '';
    if (heroImg) {
      full.srcset = heroImg.getAttribute('srcset') || '';
      full.sizes = '100vw';
      full.src = heroImg.getAttribute('src');
      full.style.objectPosition = getComputedStyle(heroImg).objectPosition;
    } else { full.src = els[els.length - 1]._img.src; }
    var b = els[els.length - 1]._img.getBoundingClientRect();
    var from = 'inset(' + b.top + 'px ' + (vw - b.right) + 'px ' + (vh - b.bottom) + 'px ' + b.left + 'px)';
    full.style.clipPath = from;
    box.appendChild(full);
    els.forEach(function (c) { if (!c._last) c.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 380, fill: 'forwards' }); });
    full.animate([{ clipPath: from }, { clipPath: 'inset(0px 0px 0px 0px)' }], { duration: 720, easing: 'cubic-bezier(.7,0,.2,1)', fill: 'forwards' });
    box.animate([{ background: '#ececec' }, { background: 'rgba(236,236,236,0)' }], { duration: 500, delay: 300, fill: 'forwards' });
    setTimeout(function () {
      box.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 260, fill: 'forwards' }).onfinish = cleanup;
    }, 760);
  }

  function onKey(e) {
    if (e.key === 'Escape' || (e.target === document.body && (e.key === 'Enter' || e.key === ' '))) {
      e.preventDefault();
      skipIt();
    }
  }
  function skipIt() {
    try { if (window.posthog && posthog.capture) posthog.capture('home_intro_skipped'); } catch (e) {}
    end(true);
  }
  skip.addEventListener('click', skipIt);
  document.addEventListener('keydown', onKey);

  function play() {
    if (ended) return;
    els.forEach(size);
    var t = 120;
    els.forEach(function (el, i) { timers.push(setTimeout(function () { bam(el); }, t)); t += GAPS[i] || 150; });
    timers.push(setTimeout(function () { end(false); }, t + 420));
  }

  // wait for the prints (max 1.8s); on a slow connection skip straight to the site
  var ready = Promise.all(els.map(function (el) {
    return el._img.decode ? el._img.decode().catch(function () {}) : new Promise(function (r) { el._img.onload = el._img.onerror = r; });
  }));
  var slow = setTimeout(function () { end(true); }, 1800);
  ready.then(function () { clearTimeout(slow); play(); });
  // safety net: never leave the page covered
  setTimeout(function () { if (!ended) end(true); }, 9000);
})();

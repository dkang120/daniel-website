(function () {
  /* keyboard shortcut: place a skip link before the site header on every page */
  var main = document.querySelector('main');
  if (main) {
    main.id = main.id || 'main-content';
    main.setAttribute('tabindex', '-1');
    var skip = document.createElement('a');
    skip.className = 'skip-link'; skip.href = '#' + main.id; skip.textContent = 'Skip to main content';
    document.body.insertBefore(skip, document.body.firstChild);
    skip.addEventListener('click', function () { setTimeout(function () { main.focus({ preventScroll: true }); }, 0); });
  }

  /* mobile menu */
  var d = document.getElementById('drawer');
  var b = document.querySelector('.header__burger');
  var c = document.querySelector('.drawer__close');
  function setMenu(open) {
    if (d.hidden === !open) return;
    d.hidden = !open;
    b.setAttribute('aria-expanded', open);
    document.body.classList.toggle('no-scroll', open);
    document.querySelectorAll('header, main, footer, .skip-link').forEach(function (region) { region.inert = open; });
    (open ? c : b).focus();
  }
  b.addEventListener('click', function () { setMenu(true); });
  c.addEventListener('click', function () { setMenu(false); });
  /* same-page links in the menu (Contact, and Work on the home page) close it first, then scroll */
  [].forEach.call(d.querySelectorAll('a[href^="#"]'), function (l) { l.addEventListener('click', function () { setMenu(false); }); });
  d.addEventListener('keydown', function (event) {
    if (event.key !== 'Tab') return;
    var links = d.querySelectorAll('a[href]');
    var lastLink = links[links.length - 1];
    if (event.shiftKey && document.activeElement === c) {
      event.preventDefault();
      lastLink.focus();
    } else if (!event.shiftKey && document.activeElement === lastLink) {
      event.preventDefault();
      c.focus();
    }
  });


  /* Letter of recommendation dialog */
  [].forEach.call(document.querySelectorAll('[data-letter]'), function (btn) {
    var dlg = document.getElementById(btn.dataset.letter);
    if (!dlg || typeof dlg.showModal !== 'function') return;
    btn.addEventListener('click', function () { dlg.showModal(); });
    dlg.querySelector('.letter__close').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  });

  /* Contact form: Formspree, with a mailto fallback */
  var form = document.getElementById('contact-form');
  if (form) {
    var status = form.querySelector('.form__status');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.name.value.trim(), email = form.email.value.trim();
      var badN = !name, badE = !/^\S+@\S+\.\S+$/.test(email);
      form.name.setAttribute('aria-invalid', badN); form.email.setAttribute('aria-invalid', badE);
      if (badN || badE) {
        status.classList.add('err');
        status.textContent = badN ? 'Add your name so I know who to reply to.' : 'That email doesn’t look right. Check it and try again.';
        (badN ? form.name : form.email).focus();
        return;
      }
      status.classList.remove('err');
      status.textContent = 'Sending…';
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error('send failed'); form.classList.add('sent'); status.textContent = 'Thanks — I’ll reply within a day.'; })
        .catch(function () {
          var body = ['Name: ' + name, 'Email: ' + email, 'Reaching out about: ' + (form.reason.value || '—'), '', form.message.value].join('\n');
          window.location.href = 'mailto:kangd4u@gmail.com?subject=' + encodeURIComponent('Hello from ' + name) + '&body=' + encodeURIComponent(body);
          status.textContent = 'Opening your email app…';
        });
    });
  }


  /* "keep going" nudge disappears after the first scroll */
  var kg = document.querySelector('.keep-going');
  if (kg) window.addEventListener('scroll', function () { if (window.scrollY > 40) kg.classList.add('gone'); }, { passive: true });

  /* case-study photo stack: click / arrow keys / swipe sends the top photo away to the back */
  (function () {
    var cs = document.querySelector('.cs');
    if (!cs) return;
    var cards = [].slice.call(cs.querySelectorAll('.cs__card')), n = cards.length;
    var live = cs.querySelector('.cs__sr'), top = 0, busy = false, drag = null, moved = false;
    var red = window.matchMedia('(prefers-reduced-motion: reduce)');
    function pos(i) { return (i - top + n) % n; }
    function layout() {
      cards.forEach(function (c, i) { c.dataset.p = pos(i); });
      live.textContent = 'Photo ' + (top + 1) + ' of ' + n;
    }
    function reflow(el) { void el.offsetWidth; }
    function next(dirSide) {                       /* top card leaves toward dirSide (-1 left, 1 right) and goes to the back */
      if (busy || n < 2) return;
      busy = true;
      var out = cards[top], cls = dirSide > 0 ? 'is-out-r' : 'is-out-l';
      var wait = red.matches ? 0 : 520;
      out.classList.add(cls);
      top = (top + 1) % n;
      cards.forEach(function (c, i) { if (c !== out) c.dataset.p = pos(i); });
      live.textContent = 'Photo ' + (top + 1) + ' of ' + n;
      setTimeout(function () {
        out.classList.add('no-tr'); out.dataset.p = n - 1; out.classList.remove(cls); out.style.transform = '';
        reflow(out); out.classList.remove('no-tr'); busy = false;
      }, wait);
    }
    function prev() {                              /* back card returns to the top from the left */
      if (busy || n < 2) return;
      busy = true;
      var back = cards[(top - 1 + n) % n];
      back.classList.add('no-tr', 'is-out-l'); back.dataset.p = 0; reflow(back);
      back.classList.remove('no-tr');
      top = (top - 1 + n) % n;
      cards.forEach(function (c, i) { if (c !== back) c.dataset.p = pos(i); });
      reflow(back); back.classList.remove('is-out-l');
      live.textContent = 'Photo ' + (top + 1) + ' of ' + n;
      setTimeout(function () { busy = false; }, red.matches ? 0 : 720);
    }
    cs.addEventListener('click', function () { if (moved) { moved = false; return; } next(-1); });
    if (n > 1) {
      var ctl = document.createElement('div'); ctl.className = 'gctl gctl--cs';
      ctl.innerHTML = '<button type="button" class="gctl__b" aria-label="Previous photo">←</button><span class="gctl__n" aria-hidden="true"></span><button type="button" class="gctl__b" aria-label="Next photo">→</button>';
      cs.parentNode.appendChild(ctl);
      var cn = ctl.querySelector('.gctl__n');
      var cnt = function () { cn.textContent = (top + 1) + ' / ' + n; };
      cnt(); new MutationObserver(cnt).observe(cs, { subtree: true, attributes: true, attributeFilter: ['data-p'] });
      ctl.children[0].addEventListener('click', function (e) { e.stopPropagation(); prev(); });
      ctl.children[2].addEventListener('click', function (e) { e.stopPropagation(); next(-1); });
    }
    cs.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); next(-1); } else if (e.key === 'ArrowLeft') { e.preventDefault(); prev(); }
    });
    cs.addEventListener('touchstart', function (e) {
      if (busy) return;
      drag = { x: e.touches[0].clientX, y: e.touches[0].clientY, on: false, dx: 0, el: cards[top] };
    }, { passive: true });
    cs.addEventListener('touchmove', function (e) {
      if (!drag) return;
      var dx = e.touches[0].clientX - drag.x, dy = e.touches[0].clientY - drag.y;
      if (!drag.on) {
        if (Math.abs(dx) < 8 || Math.abs(dx) < Math.abs(dy)) return;
        drag.on = true; drag.el.classList.add('no-tr');
      }
      drag.dx = dx;
      drag.el.style.transform = 'translateX(' + dx + 'px) rotate(' + (dx / 14) + 'deg)';
    }, { passive: true });
    cs.addEventListener('touchend', function () {
      if (!drag) return;
      var s = drag; drag = null;
      if (!s.on) return;
      moved = true; setTimeout(function () { moved = false; }, 400);
      s.el.classList.remove('no-tr'); reflow(s.el);
      if (Math.abs(s.dx) > cs.offsetWidth * 0.18) { s.el.style.transform = ''; next(s.dx > 0 ? 1 : -1); }
      else { s.el.style.transform = ''; }
    }, { passive: true });
  })();

  /* hero gallery: one image at a time; click / arrow keys / swipe */
  var hero = document.querySelector('.hero');
  if (!hero) { document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); }); return; }
  var slides = [].slice.call(hero.querySelectorAll('.hero__slide'));
  var cur = 0, busy = false;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var DUR = 560, EASE = 'cubic-bezier(0.65, 0, 0.35, 1)';

  function tone(i) { document.body.classList.toggle('hero-dark', slides[i].dataset.tone === 'dark'); }
  /* Keep the opening choice in sync with the early image preload. */
  var pick = document.documentElement.dataset.openingPhoto === '3' ? 2 : 0;
  if (pick) {
    hero.insertBefore(slides[pick], slides[0]);
    slides.unshift(slides.splice(pick, 1)[0]);
  }
  var START = 0;
  slides.forEach(function (slide, i) {
    slide.classList.toggle('is-active', i === START);
    slide.setAttribute('aria-hidden', i !== START);
    slide.setAttribute('aria-label', (i + 1) + ' of ' + slides.length);
  });
  tone(START);

  function loadSlide(slide, priority) {
    var img = slide.querySelector('img.hero__img');
    if (!img.srcset) {
      img.fetchPriority = priority;
      img.srcset = img.dataset.srcset;
      img.src = img.dataset.src;
    } else if (priority === 'high') {
      img.fetchPriority = priority;
    }
    if (slide.classList.contains('hero__slide--fit') && innerWidth < 1008) {
      if (!slide.blurImage) {
        var blur = slide.blurImage = new Image();
        blur.src = new URL(img.dataset.src.replace('-2000.', '-900.'), document.baseURI);
        slide.style.setProperty('--slide-blur', 'url("' + blur.src + '")');
      }
    }
    var decoded = img.complete && img.naturalWidth;
    if (decoded && (!slide.blurImage || slide.blurImage.complete)) return null;
    return Promise.all([img, slide.blurImage].filter(Boolean).map(function (image) {
      return image.decode().catch(function () {});
    }));
  }

  loadSlide(slides[START], 'high');

  /* Focus pull: on the landing photo only, a soft light settles on Daniel once the photo has landed.
     A hand-traced copy with the background slightly dimmed of that photo (data-focus) fades in over it. Off for reduced motion. */
  (function () {
    var slide = slides[START], img = slide.querySelector('img.hero__img');
    if (!img || !img.dataset.focus || reduce.matches) return;
    var f = new Image();
    f.className = 'hero__focus'; f.alt = ''; f.setAttribute('aria-hidden', 'true'); f.decoding = 'async';
    f.sizes = img.sizes || '100vw'; f.setAttribute('style', img.getAttribute('style') || '');
    f.srcset = img.dataset.focus;
    img.insertAdjacentElement('afterend', f);
    var doc = document.documentElement;
    function introDone() { return !/dk-(intro|cover)/.test(doc.className) && !document.querySelector('.dki'); }
    function whenIntroDone(cb) {
      if (introDone()) return cb();
      var mo = new MutationObserver(function () { if (introDone()) { mo.disconnect(); cb(); } });
      mo.observe(doc, { attributes: true, attributeFilter: ['class'], childList: true, subtree: true });
    }
    Promise.all([img, f].map(function (im) { return (im.decode ? im.decode() : Promise.resolve()).catch(function () {}); }))
      .then(function () { whenIntroDone(function () { setTimeout(function () { slide.classList.add('is-focus'); }, 700); }); });
  })();



  async function go(dir) {
    if (busy || slides.length < 2) return;
    busy = true;
    var next = (cur + dir + slides.length) % slides.length;
    var a = slides[cur], n = slides[next];
    var ready = loadSlide(n, 'high');
    if (ready) await ready;
    tone(next);
    n.setAttribute('aria-hidden', 'false'); a.setAttribute('aria-hidden', 'true');
    function done() {
      a.classList.remove('is-active', 'is-moving'); n.classList.remove('is-moving'); n.classList.add('is-active');
      cur = next; busy = false;
    }
    if (reduce.matches || !a.animate) { done(); return; }
    a.classList.add('is-moving'); n.classList.add('is-moving');
    var o = { duration: DUR, easing: EASE, fill: 'both' };
    a.animate([{ transform: 'translateX(0)' }, { transform: 'translateX(' + (-100 * dir) + '%)' }], o);
    var anim = n.animate([{ transform: 'translateX(' + (100 * dir) + '%)' }, { transform: 'translateX(0)' }], o);
    anim.onfinish = function () { a.getAnimations().forEach(function (x) { x.cancel(); }); n.getAnimations().forEach(function (x) { x.cancel(); }); done(); };
  }

  hero.addEventListener('click', function () { go(1); });
  /* labeled previous / next buttons + visible position (keyboard and screen readers get real controls) */
  (function () {
    var ctl = document.createElement('div'); ctl.className = 'gctl';
    ctl.innerHTML = '<button type="button" class="gctl__b" aria-label="Previous photo">←</button><span class="gctl__n" role="status" aria-atomic="true"></span><button type="button" class="gctl__b" aria-label="Next photo">→</button>';
    hero.appendChild(ctl);
    var cn = ctl.querySelector('.gctl__n');
    /* 2026-12-20: the number rolls up to the next one (down when going back), like the letter-roll links */
    cn.innerHTML = '<span class="gctl__d"></span> / ' + slides.length;
    var dg = cn.firstChild, shown = -1;
    function cnt() {
      var i = slides.findIndex(function (s) { return s.getAttribute('aria-hidden') === 'false'; });
      if (i === shown) return;
      var prev = shown; shown = i;
      cn.setAttribute('aria-label', (i + 1) + ' of ' + slides.length);
      var nw = document.createElement('i'); nw.textContent = i + 1;
      var old = dg.firstChild;
      if (!old || reduce.matches || !nw.animate) { dg.textContent = ''; dg.appendChild(nw); return; }
      var dir = (i === (prev + 1) % slides.length) ? 1 : -1;
      dg.appendChild(nw);
      var o = { duration: 380, easing: 'cubic-bezier(.22,1,.36,1)' };
      old.animate([{ transform: 'translateY(0)' }, { transform: 'translateY(' + (-100 * dir) + '%)' }], o).onfinish = function () { old.remove(); };
      nw.animate([{ transform: 'translateY(' + (100 * dir) + '%)' }, { transform: 'translateY(0)' }], o);
    }
    cnt();
    ctl.addEventListener('click', function (e) { e.stopPropagation(); });
    ctl.addEventListener('pointerdown', function (e) { e.stopPropagation(); });
    ctl.children[0].addEventListener('click', function () { go(-1); });
    ctl.children[2].addEventListener('click', function () { go(1); });
    new MutationObserver(cnt).observe(hero, { subtree: true, attributes: true, attributeFilter: ['aria-hidden'] });
  })();
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { setMenu(false); return; }
    if (e.altKey || e.ctrlKey || e.metaKey || !d.hidden) return;
    var t = e.target.tagName;
    if (!hero.contains(e.target) && (e.target !== document.body || e.key === 'ArrowUp' || e.key === 'ArrowDown')) return;
    if (t === 'INPUT' || t === 'TEXTAREA' || t === 'SELECT') return;
    if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); go(-1); }
  });

  /* touch swipe */
  var x0 = null, y0 = null, swiped = false;
  hero.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; swiped = false; }, { passive: true });
  hero.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
    x0 = null;
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) { swiped = true; go(dx < 0 ? 1 : -1); }
  }, { passive: true });
  hero.addEventListener('click', function (e) { if (swiped) { e.stopImmediatePropagation(); swiped = false; } }, true);

})();

/* Stat counters: 155K+ / 1,000+ count up (a b[data-static] like #1 stays as is) from 0 once per visit, the first time they're on screen,
   after the photocard intro has finished (skipped for reduced motion). Commas stay while counting; widths are
   locked so nothing next to them shifts. */
(function () {
  var els = [].slice.call(document.querySelectorAll('.proof b:not([data-static]), .ey-proof b:not([data-static])'));
  if (!els.length || !('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var seen = false;
  try { seen = sessionStorage.getItem('dk_counted') === '1'; } catch (e) {}
  if (seen) return;
  var doc = document.documentElement;
  els.forEach(function (b) {
    var m = b.textContent.trim().match(/^([^\d]*)(\d[\d,]*(?:\.\d+)?)(.*)$/); if (!m) return;
    b._pre = m[1]; b._to = parseFloat(m[2].replace(/,/g, '')); b._suf = m[3]; b._comma = m[2].indexOf(',') > -1; b._final = b.textContent;
    b.setAttribute('aria-label', b._final);
    b.style.fontVariantNumeric = 'tabular-nums'; b.style.display = 'inline-block'; b.style.minWidth = b.getBoundingClientRect().width + 'px';
    b.textContent = b._pre + '0' + b._suf;
  });
  function fmt(b, v) { var n = Math.round(v); return b._pre + (b._comma ? n.toLocaleString('en-US') : n) + b._suf; }
  function run(b) {
    if (b._done || b._to == null) return; b._done = true;
    var t0 = null, dur = 1300;
    function step(t) {
      if (!t0) t0 = t; var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      b.textContent = p < 1 ? fmt(b, b._to * e) : b._final;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  function start() {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return; io.unobserve(e.target);
        var b = e.target, i = els.indexOf(b);
        setTimeout(function () { run(b); try { sessionStorage.setItem('dk_counted', '1'); } catch (x) {} }, 250 + i * 120);
      });
    }, { threshold: .6 });
    els.forEach(function (b) { if (b.offsetParent !== null) io.observe(b); else b.textContent = b._final; });
  }
  /* wait until the photocard intro has fully opened into the hero and its layer (.dki) is gone */
  function introDone() { return !/dk-(intro|cover)/.test(doc.className) && !document.querySelector('.dki'); }
  if (introDone()) start();
  else {
    var mo = new MutationObserver(function () { if (introDone()) { mo.disconnect(); start(); } });
    mo.observe(doc, { attributes: true, attributeFilter: ['class'], childList: true, subtree: true });
  }
})();

/* 2026-12-20: arrows in plain links (closing row, back to top) sit in their own span so they can nudge on hover */
[].forEach.call(document.querySelectorAll('.pv-close__a a, .ft__top'), function (a) {
  if (a.children.length) return;
  var m = a.textContent.match(/^(.*?)\s*([↗→↑])\s*$/); if (!m) return;
  a.textContent = m[1] + ' ';
  var s = document.createElement('span'); s.className = 'arr arr--' + ({'↗':'ne','→':'e','↑':'n'})[m[2]]; s.textContent = m[2]; s.setAttribute('aria-hidden', 'true');
  a.appendChild(s);
});

/* iOS Safari only applies :active (the tile tap feedback) when a touch listener exists */
document.addEventListener('touchstart', function () {}, { passive: true });

/* Copy email (desktop): clicking the email copies it and shows a small toast instead of opening a mail app */
(function () {
  if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches || !navigator.clipboard) return;
  var toast = null, tm = null;
  function show(msg) {
    if (!toast) { toast = document.createElement('div'); toast.className = 'toast'; toast.setAttribute('role', 'status'); document.body.appendChild(toast); }
    toast.textContent = msg; toast.classList.add('on'); clearTimeout(tm); tm = setTimeout(function () { toast.classList.remove('on'); }, 1800);
  }
  /* 2026-12-20: the link itself says "copied ✓" for 2s, right where you clicked */
  function copied(a) {
    if (a._copyT) { clearTimeout(a._copyT); } else { a._copyHTML = a.innerHTML; a.style.minWidth = a.getBoundingClientRect().width + 'px'; }
    a.textContent = 'copied ✓'; a.classList.add('is-copied');
    a._copyT = setTimeout(function () { a.innerHTML = a._copyHTML; a.classList.remove('is-copied'); a.style.minWidth = ''; a._copyT = 0; }, 2000);
  }
  window.__dkToast = show;
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="mailto:"]'); if (!a || a.closest('.rsm')) return;
    var addr = a.getAttribute('href').slice(7).split('?')[0];
    e.preventDefault();
    navigator.clipboard.writeText(addr).then(function () { copied(a); }, function () { location.href = a.href; });
  });
})();

/* Résumé preview (desktop): opens the PDF in a panel with Download / Email, instead of jumping to the raw file */
(function () {
  if (!window.matchMedia('(min-width: 1008px)').matches) return;
  var box = null, last = null;
  function close() {
    if (!box) return;
    var closing = box;
    box = null;
    closing.classList.remove('on');
    closing.inert = true;
    document.body.classList.remove('no-scroll');
    document.querySelectorAll('header, main, footer, .skip-link').forEach(function (region) { region.inert = false; });
    setTimeout(function () { closing.remove(); }, 220);
    if (last) last.focus();
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="Daniel-Kang-Resume.pdf"]'); if (!a || a.hasAttribute('download') || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    if (box) return;
    last = a; var url = a.href;
    box = document.createElement('div'); box.className = 'rsm'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Résumé preview');
    box.innerHTML = '<div class="rsm__bg" data-x></div><div class="rsm__card"><div class="rsm__top"><p>Résumé · Daniel Kang</p><div class="rsm__act">' +
      '<a class="btn" href="' + url + '" download="Daniel-Kang-Resume.pdf">Download</a><a class="btn" href="mailto:kangd4u@gmail.com?subject=Hi%20Daniel">Email me</a>' +
      '<button class="rsm__x" type="button" aria-label="Close" data-x>×</button></div></div><iframe src="' + url + '#view=FitH" title="Daniel Kang résumé"></iframe></div>';
    document.body.appendChild(box); document.body.classList.add('no-scroll');
    document.querySelectorAll('header, main, footer, .skip-link').forEach(function (region) { region.inert = true; });
    var preview = box;
    requestAnimationFrame(function () {
      if (box !== preview) return;
      preview.classList.add('on');
      preview.querySelector('.rsm__x').focus();
    });
    box.addEventListener('click', function (ev) { if (ev.target.hasAttribute('data-x')) close(); });
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
})();

/* The matching preload and script use the same versioned URL. */
(function () {
  var mode = matchMedia('(min-width:1008px)').matches ? 'desktop' : 'mobile';
  var preload = document.querySelector('link[as="script"][href*="/' + mode + '.js"]');
  if (!preload) return;
  var script = document.createElement('script');
  script.src = preload.href;
  document.head.appendChild(script);
})();

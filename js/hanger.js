/* Side project hanger: a small tab on the right edge that slides out a card for the Bloom spec deck.
   Not part of Work or Experience on purpose; it's a side piece. */
(function () {
  var script = document.currentScript;
  var base = new URL('../', script.src).href;
  var PDF = base + 'assets/Bloom-Spec-Daniel-Kang.pdf?v=1';
  var COVER = base + 'images/side-bloom-cover.webp';

  function track(n, p) { try { window.posthog && window.posthog.capture(n, p); } catch (e) {} }
  function el(t, c, txt) { var n = document.createElement(t); if (c) n.className = c; if (txt) n.textContent = txt; return n; }

  var tab = el('button', 'hang-tab');
  tab.type = 'button';
  tab.setAttribute('aria-expanded', 'false');
  tab.setAttribute('aria-controls', 'hang-card');
  tab.innerHTML = '<span class="hang-tab__dot" aria-hidden="true"></span><span class="hang-tab__t">Side project</span>';

  var card = el('aside', 'hang');
  card.id = 'hang-card';
  card.hidden = true;
  card.setAttribute('aria-label', 'Side project: Bloom Nutrition spec deck');
  card.innerHTML =
    '<button class="hang__x" type="button" aria-label="Close"><svg width="11" height="11" viewBox="0 0 15 15" fill="none" stroke="currentColor"><path d="M.5.5l14 14M14.5.5l-14 14"/></svg></button>' +
    '<a class="hang__img" href="' + PDF + '" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><img src="' + COVER + '" alt="" width="1200" height="675" loading="lazy" decoding="async"></a>' +
    '<p class="hang__eyebrow muted">Side project · Spec work</p>' +
    '<p class="hang__t">Bloom Nutrition: a social &amp; paid spec</p>' +
    '<p class="hang__p">A Dry January creator campaign for Bloom Pop I built on my own, from strategy to paid plan. Not client work.</p>' +
    '<a class="hang__cta" href="' + PDF + '" target="_blank" rel="noopener">View the deck (PDF) <span aria-hidden="true">↗</span></a>' +
    '<p class="hang__meta muted">24 slides · about 8 minutes</p>';

  document.body.appendChild(tab);
  document.body.appendChild(card);

  var x = card.querySelector('.hang__x');
  function open() {
    card.hidden = false; tab.setAttribute('aria-expanded', 'true'); tab.classList.add('hang-tab--open');
    var ask = document.getElementById('ask-panel'); var askBtn = document.querySelector('.ask-btn');
    if (ask && !ask.hidden && askBtn) askBtn.click();
    track('side_project_open', { page: location.pathname });
  }
  function shut(focusTab) {
    card.hidden = true; tab.setAttribute('aria-expanded', 'false'); tab.classList.remove('hang-tab--open');
    if (focusTab) tab.focus();
  }
  tab.addEventListener('click', function () { card.hidden ? open() : shut(); });
  x.addEventListener('click', function () { shut(true); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !card.hidden) shut(true); });
  document.addEventListener('click', function (e) { if (!card.hidden && !card.contains(e.target) && !tab.contains(e.target)) shut(); });
  card.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { track('side_project_pdf_click', { page: location.pathname }); }); });
  // Close this card if Ask Daniel opens.
  var askBtn = document.querySelector('.ask-btn');
  if (askBtn) askBtn.addEventListener('click', function () { if (!card.hidden) shut(); });

  // Appear after a little scroll (or 4s), never during the homepage intro. One gentle peek per session.
  var shown = false;
  function show() {
    if (shown || document.documentElement.classList.contains('dk-intro')) return;
    shown = true; tab.classList.add('hang-tab--in');
    try {
      if (!sessionStorage.getItem('dk_hang_peek') && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
        sessionStorage.setItem('dk_hang_peek', '1');
        setTimeout(function () { tab.classList.add('hang-tab--peek'); setTimeout(function () { tab.classList.remove('hang-tab--peek'); }, 1400); }, 600);
      }
    } catch (e) {}
  }
  // Phones: tuck the tab away while scrolling down so it never covers what you're reading; bring it back on scroll up.
  var mq = matchMedia('(max-width:1007px)'), lastY = scrollY, anchor = scrollY, dir = 0;
  addEventListener('scroll', function () {
    var y = scrollY, d = y > lastY ? 1 : y < lastY ? -1 : dir;
    if (d !== dir) { anchor = lastY; dir = d; }
    if (y > innerHeight * 0.35) show();
    if (mq.matches) {
      if (dir > 0 && y - anchor > 24 && y > 120) tab.classList.add('hang-tab--hide');
      else if (dir < 0 && anchor - y > 24) tab.classList.remove('hang-tab--hide');
    } else tab.classList.remove('hang-tab--hide');
    lastY = y;
  }, { passive: true });
  setTimeout(function wait() { document.documentElement.classList.contains('dk-intro') ? setTimeout(wait, 500) : show(); }, 4000);
})();

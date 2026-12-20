/* Premium pass, idea 8 (2026-12-19): thin scroll line on the right edge, itseileenyang.com's style. */
(function () {
  if (!document.documentElement.classList.contains('pv8')) return;
  function init() {
    var bar = document.createElement('div'); bar.className = 'pv-progress'; bar.setAttribute('aria-hidden', 'true'); bar.innerHTML = '<i></i>';
    document.body.appendChild(bar); var fill = bar.firstChild, t;
    function prog() { var h = document.documentElement.scrollHeight - innerHeight; fill.style.transform = 'scaleY(' + (h > 0 ? Math.min(1, scrollY / h) : 0) + ')'; bar.classList.add('is-on'); clearTimeout(t); t = setTimeout(function () { bar.classList.remove('is-on'); }, 400); }
    addEventListener('scroll', prog, { passive: true }); prog();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* Round 2 preview: ?r=1,4 keeps only those ideas, ?r=0 shows the live site's look. */
(function () {
  var m = /[?&]r=([0-9,]+)/.exec(location.search); if (!m) return;
  var keep = m[1].split(','), h = document.documentElement;
  for (var i = 1; i <= 8; i++) if (keep.indexOf(String(i)) < 0) h.classList.remove('r' + i);
})();

/* Footer: mark the page you're on (Eileen-style square). A page with its own footer link
   (e.g. /work/spec/) marks only that link; other /work/* pages mark "work". */
(function () {
  var path = location.pathname.replace(/index\.html$/, '');
  var own = [], work = [];
  [].forEach.call(document.querySelectorAll('.ft__list a[href]'), function (a) {
    if (/^(mailto:|https?:\/\/(?!hidanielkang))/.test(a.getAttribute('href')) || a.target === '_blank') return;
    var p = a.pathname.replace(/index\.html$/, '');
    if (p === '/') { if (a.hash === '#work' && (path === '/' || /^\/work\//.test(path))) work.push(a); }
    else if (p.length > 1 && path.indexOf(p) === 0) own.push(a);
  });
  (own.length ? own : work).forEach(function (a) { a.classList.add('is-here'); a.setAttribute('aria-current', 'page'); });
})();

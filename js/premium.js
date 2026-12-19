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

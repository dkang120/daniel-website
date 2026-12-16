/* "in progress" label for projects without a case page yet (2026-12-16), after itseileenyang.com:
   the tile isn't a link; a small mono label follows the mouse. On touch, a tap shows it on the tile. */
(function () {
  var els = document.querySelectorAll('[data-progress]');
  if (!els.length) return;
  var lb = document.createElement('span'), t = 0;
  lb.className = 'ipl'; lb.setAttribute('aria-hidden', 'true'); lb.textContent = 'in progress';
  document.body.append(lb);
  function at(e) {
    var x = Math.min(e.clientX + 16, innerWidth - lb.offsetWidth - 8), y = Math.max(e.clientY - 34, 8);
    lb.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
  }
  function hide() { lb.classList.remove('is-on'); }
  [].forEach.call(els, function (el) {
    el.addEventListener('pointermove', function (e) {
      if (e.pointerType === 'touch') return;
      var on = !!e.target.closest('.proj__media'); if (on) at(e); lb.classList.toggle('is-on', on);
    }, { passive: true });
    el.addEventListener('pointerleave', function (e) { if (e.pointerType !== 'touch') hide(); });
    el.addEventListener('click', function (e) {
      at(e); lb.classList.add('is-on', 'is-hit');
      clearTimeout(t); t = setTimeout(function () { lb.classList.remove('is-hit'); if (matchMedia('(hover: none)').matches) hide(); }, matchMedia('(hover: none)').matches ? 1600 : 180);
      try { if (window.posthog && posthog.capture) posthog.capture('in_progress_click', { project: 'mai-mai' }); } catch (_) {}
    });
  });
  addEventListener('scroll', hide, { passive: true });
})();

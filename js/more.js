/* "more work" dropdown (2026-12-11): projects 05–07 fold under the section opener.
   Remembers open/closed for the session so coming back from a case page lands in the same spot. */
(function () {
  var btn = document.querySelector('.sec-h__btn'), box = document.getElementById('more-work');
  if (!btn || !box) return;
  function ss(v) { try { if (v === undefined) return sessionStorage.getItem('dk_more'); sessionStorage.setItem('dk_more', v); } catch (e) { return null; } }
  function set(open, instant) {
    if (instant) box.classList.add('more--instant');
    box.classList.toggle('is-open', open); btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    box.inert = !open; ss(open ? '1' : '0');
    if (instant) requestAnimationFrame(function () { requestAnimationFrame(function () { box.classList.remove('more--instant'); }); });
  }
  box.classList.add('more--js');
  var hashIn = location.hash && box.querySelector(location.hash.replace(/[^#\w-]/g, ''));
  set(ss() === '1' || !!hashIn, true);
  btn.addEventListener('click', function () {
    var open = !box.classList.contains('is-open'); set(open);
    try { if (window.posthog && posthog.capture) posthog.capture('more_work_toggle', { open: open }); } catch (e) {}
  });
})();

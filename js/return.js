/* Return to where you left off (2026-12-04)
   Home: remembers the scroll spot; coming back (browser Back, swipe back, or a case page's
   "Work" link) puts you there again instead of the top.
   Case pages: "Work" links go Back in history when you arrived from the homepage. */
(function () {
  var KEY = 'dk_home_y', root = location.pathname.replace(/index\.html$/, '');
  var isHome = /^\/(index\.html)?$/.test(location.pathname);
  function ss(k, v) { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch (e) { return null; } }

  if (isHome) {
    var nav = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
    var back = (nav && nav.type === 'back_forward') || ss('dk_return') === '1';
    ss('dk_return', '0');
    var saved = parseFloat(ss(KEY));
    var locked = false;
    function save() { if (!locked) ss(KEY, String(window.scrollY)); }
    var t; addEventListener('scroll', function () { clearTimeout(t); t = setTimeout(save, 120); }, { passive: true });
    addEventListener('pagehide', save);
    document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('a') && !e.defaultPrevented) { save(); locked = true; setTimeout(function () { locked = false; }, 2500); } }, true);
    if (back && saved > 0 && !location.hash) {
      if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
      var moved = false;
      ['wheel', 'touchstart', 'keydown'].forEach(function (ev) { addEventListener(ev, function () { moved = true; }, { passive: true, once: true }); });
      function go() { if (moved) return; window.scrollTo(0, saved); if (window.__lenis) window.__lenis.scrollTo(saved, { immediate: true, force: true }); }
      go(); requestAnimationFrame(go);
      addEventListener('load', function () { go(); setTimeout(go, 150); setTimeout(go, 600); });
    }
    addEventListener('pageshow', function (e) { locked = false; if (e.persisted && saved > 0) window.scrollTo(0, parseFloat(ss(KEY)) || saved); });
    return;
  }

  /* Case pages: "Work" → back to the exact spot on the homepage */
  var ref = document.referrer, fromHome = false;
  try { var r = new URL(ref); fromHome = r.origin === location.origin && /^\/(index\.html)?$/.test(r.pathname); } catch (e) {}
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href$="#work"]');
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    if (fromHome && history.length > 1) { e.preventDefault(); history.back(); }
    else { ss('dk_return', '0'); }
  });
})();

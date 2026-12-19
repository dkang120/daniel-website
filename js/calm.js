/* Smoother scrolling past the looping work videos (2026-12-19).
   Decoding several videos at once is what drops frames while scrolling. A video only plays once most of it is on screen,
   so at most one row plays at a time; mode "scroll" also holds them still while the page is moving. */
(function () {
  var m = (location.search.match(/[?&]calm=(\w+)/) || [0, 'scroll'])[1];
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  function init() {
    var vids = [].slice.call(document.querySelectorAll('video[data-loop], .rec video'));
    if (!vids.length) return;
    /* while the home intro plays, load the first row's videos so they start at once when reached */
    if (document.documentElement.classList.contains('dk-intro') && !(navigator.connection && navigator.connection.saveData))
      vids.slice(0, 2).forEach(function (v) { v.preload = 'auto'; try { v.load(); } catch (e) {} });
    var seen = new Map(), moving = false, t = 0;
    function want(v) { return m === 'off' || ((seen.get(v) || 0) >= 0.6 && !(m === 'scroll' && moving)); }
    function sync(v) { if (want(v)) { if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } } else if (!v.paused) v.pause(); }
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { seen.set(e.target, e.intersectionRatio); sync(e.target); }); }, { threshold: [0, 0.6] });
    vids.forEach(function (v) { seen.set(v, 0); io.observe(v); v.addEventListener('play', function () { if (!want(v)) v.pause(); }); });
    addEventListener('scroll', function () {
      if (m !== 'scroll') return;
      if (!moving) { moving = true; vids.forEach(sync); }
      clearTimeout(t); t = setTimeout(function () { moving = false; vids.forEach(sync); }, 140);
    }, { passive: true });
  }
  if (document.readyState === 'complete') init(); else addEventListener('load', init);
})();

/* Work-tile videos (2026-12-19). Each video loads ahead of time and starts just before it scrolls into view, so it is
   already playing when you reach it; it pauses again once it is well off screen, so only the tiles near the screen decode.
   (?calm=scroll restores the earlier hold-while-scrolling behaviour, for comparison on previews.) */
(function () {
  var m = (location.search.match(/[?&]calm=(\w+)/) || [0, 'early'])[1];
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var save = !!(navigator.connection && navigator.connection.saveData);
  function init() {
    var vids = [].slice.call(document.querySelectorAll('video[data-loop], .rec video'));
    if (!vids.length) return;
    /* while the home intro plays, load the first row's videos so they start at once when reached */
    if (document.documentElement.classList.contains('dk-intro') && !save)
      vids.slice(0, 2).forEach(function (v) { v.preload = 'auto'; try { v.load(); } catch (e) {} });
    var near = new Map(), ratio = new Map(), moving = false, t = 0;
    function want(v) {
      if (m === 'scroll' || (m === 'mix' && !v.closest('.rec'))) return (ratio.get(v) || 0) >= 0.6 && !moving;
      return !!near.get(v);
    }
    function sync(v) { if (want(v)) { if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } } else if (!v.paused) v.pause(); }
    vids.forEach(function (v) { near.set(v, false); ratio.set(v, 0); v.addEventListener('play', function () { if (!want(v)) v.pause(); }); });
    /* one screen ahead: start downloading, so the first frames are ready */
    if (!save) {
      var pre = new IntersectionObserver(function (es) { es.forEach(function (e) {
        if (e.isIntersecting && e.target.preload !== 'auto') { e.target.preload = 'auto'; try { e.target.load(); } catch (x) {} pre.unobserve(e.target); }
      }); }, { rootMargin: '0px 0px 100% 0px' });
      vids.forEach(function (v) { pre.observe(v); });
    }
    /* a quarter screen ahead: start playing; pause once it is a fifth of a screen past */
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { near.set(e.target, e.isIntersecting); sync(e.target); }); }, { rootMargin: '20% 0px 25% 0px' });
    var rio = new IntersectionObserver(function (es) { es.forEach(function (e) { ratio.set(e.target, e.intersectionRatio); sync(e.target); }); }, { threshold: [0, 0.6] });
    vids.forEach(function (v) { io.observe(v); rio.observe(v); });
    addEventListener('scroll', function () {
      if (m === 'early') return;
      if (!moving) { moving = true; vids.forEach(sync); }
      clearTimeout(t); t = setTimeout(function () { moving = false; vids.forEach(sync); }, 140);
    }, { passive: true });
  }
  if (document.readyState === 'complete') init(); else addEventListener('load', init);
})();

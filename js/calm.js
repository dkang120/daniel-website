/* Work videos (2026-12-19). Default "mix": the work-tile clips (.rec: JC, TMU, ModelLab) load a screen ahead and start a
   quarter screen before they scroll into view, so they are already playing when you reach them, and pause once well past.
   Since 2026-12-23 this covers every looping tile, Mai Mai included (it could get stuck paused before).
   Works with any clip file. ?calm=early (everything early) or ?calm=scroll (old hold-while-scrolling) for comparison. */
(function () {
  var m = (location.search.match(/[?&]calm=(\w+)/) || [0, 'mix'])[1];
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var save = !!(navigator.connection && navigator.connection.saveData);
  function init() {
    var vids = [].slice.call(document.querySelectorAll('video[data-loop], .rec video'));
    if (!vids.length) return;
    var near = new Map(), ratio = new Map(), moving = false, t = 0;
    function want(v) {
      if (m === 'scroll') return (ratio.get(v) || 0) >= 0.6 && !moving;
      return !!near.get(v);
    }
    function sync(v) { if (want(v)) { if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } } else if (!v.paused) v.pause(); }
    vids.forEach(function (v) { near.set(v, false); ratio.set(v, 0); v.addEventListener('canplay', function () { sync(v); }); /* load() cancels a play already asked for, so ask again */ v.addEventListener('play', function () { if (!want(v)) v.pause(); }); });
    /* one screen ahead: start downloading, so the first frames are ready */
    if (!save) {
      var pre = new IntersectionObserver(function (es) { es.forEach(function (e) {
        if (e.isIntersecting && e.target.preload !== 'auto') { e.target.preload = 'auto'; pre.unobserve(e.target); if (e.target.paused && !e.target.readyState) { try { e.target.load(); } catch (x) {} } sync(e.target); }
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
  /* no tile video downloads until the visitor starts scrolling (2026-12-23): the posters are already in place, and the first screen loads ~1 MB lighter */
  function start() { if (scrollY > 10) init(); else addEventListener('scroll', init, { once: true, passive: true }); }
  if (document.readyState === 'complete') start(); else addEventListener('load', start);
})();

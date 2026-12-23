/* Recording slots (2026-12-19). frame 'full' = a scene clip that covers the whole tile; frame 'scene' = a still scene photo with a video over the laptop screen only (Eileen-style). Each entry puts a screen recording on top of a work tile's photo.
   To turn one on: drop the compressed MP4 + poster in media/ and images/, then fill in src and poster.
   Empty slots stay hidden for visitors; open the page with ?rec=preview to see where they sit. */
(function () {
  var SLOTS = [
    { tile: '#p-tmu .proj__tile--w', frame: 'scene', scene: 'images/tile-tmu-scene.webp?v=2', src: 'media/tile-tmu-screen.mp4?v=3', poster: 'images/tile-tmu-screen.webp?v=2' },
    { tile: '#p-tmu .proj__tile--n', frame: 'full',  src: 'media/tile-tmu-narrow.mp4?v=6', poster: 'images/tile-tmu-narrow.webp?v=6' },
    { tile: '#p-jc .proj__tile--w',  frame: 'scene', scene: 'images/tile-jc-scene.webp?v=2',  src: 'media/tile-jc-screen.mp4?v=3',  poster: 'images/tile-jc-screen.webp?v=2' },
    { tile: '#p-jc .proj__tile--n',  frame: 'full',  src: 'media/tile-jc-narrow.mp4?v=6',  poster: 'images/tile-jc-narrow.webp?v=6' }
  ];
  var preview = /[?&]rec=preview\b/.test(location.search);
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var live = [];
  SLOTS.forEach(function (s) {
    var tile = document.querySelector(s.tile);
    if (!tile || (!s.src && !preview)) return;
    var host = tile.querySelector('.proj__in') || tile;
    var box = document.createElement('span');
    box.className = 'rec rec--' + s.frame + (s.src ? '' : ' rec--empty');
    box.setAttribute('aria-hidden', 'true');
    if (s.src) {
      var v = document.createElement('video');
      v.muted = true; v.loop = true; v.playsInline = true; v.preload = 'none';
      v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('tabindex', '-1');
      if (s.poster) v.poster = s.poster;
      v.src = s.src;
      if (s.scene) {
        // frame 'scene': still photo of the whole scene + a sharp video over the laptop screen only (Eileen's build)
        var st = document.createElement('span'); st.className = 'rec__stage';
        var im = document.createElement('img'); im.loading = 'lazy'; im.src = s.scene; im.alt = ''; im.decoding = 'async';
        st.appendChild(im); st.appendChild(v); box.appendChild(st);
      } else box.appendChild(v);
      live.push(v);
    } else {
      var t = document.createElement('span'); t.textContent = s.label; box.appendChild(t);
    }
    if (s.hide) [].forEach.call(host.querySelectorAll(s.hide), function (el) { el.classList.add('rec-hide'); });
    if ((s.frame === 'full' || s.frame === 'scene') && s.src) host.classList.add('rec-full-on');
    host.appendChild(box);
  });
  if (!live.length || reduce || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.isIntersecting) { var p = e.target.play(); if (p && p.catch) p.catch(function () {}); }
      else e.target.pause();
    });
  }, { rootMargin: '100px 0px' });
  function start() { live.forEach(function (v) { io.observe(v); }); }
  if (scrollY > 10) start(); else addEventListener('scroll', start, { once: true, passive: true }); // videos wait for the first scroll
})();

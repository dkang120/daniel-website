/* Recording slots (2026-12-19). Each entry puts a screen recording on top of a work tile's photo.
   To turn one on: drop the compressed MP4 + poster in media/ and images/, then fill in src and poster.
   Empty slots stay hidden for visitors; open the page with ?rec=preview to see where they sit. */
(function () {
  var SLOTS = [
    { tile: '#p-maimai .proj__tile--w', frame: 'desk',  hide: '',            src: '', poster: '', label: 'Mai Mai launch plan · 15–20s' },
    { tile: '#p-tmu .proj__tile--w',    frame: 'desk',  hide: '.scr',        src: '', poster: '', label: 'TMU LinkedIn page · 15–20s' },
    { tile: '#p-jc .proj__tile--n',     frame: 'phone', hide: '.feed',       src: '', poster: '', label: 'JC in Me Instagram · 15s' }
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
      box.appendChild(v); live.push(v);
    } else {
      var t = document.createElement('span'); t.textContent = s.label; box.appendChild(t);
    }
    if (s.hide) [].forEach.call(host.querySelectorAll(s.hide), function (el) { el.classList.add('rec-hide'); });
    host.appendChild(box);
  });
  if (!live.length || reduce || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.isIntersecting) { var p = e.target.play(); if (p && p.catch) p.catch(function () {}); }
      else e.target.pause();
    });
  }, { rootMargin: '100px 0px' });
  live.forEach(function (v) { io.observe(v); });
})();

/* Fitness 19 card (2026-12-11): the narrow tile plays Fitness 19's own promo ("A Gym Built For YOU!",
   their official YouTube channel) muted and looping once it scrolls into view. Desktop + fine pointer only,
   off with reduced motion or data saver; everyone else sees the still. The embed never takes clicks,
   so the whole card still opens the case page. */
(function () {
  var box = document.querySelector('.f19-vid[data-yt]');
  if (!box || !window.IntersectionObserver) return;
  var c = navigator.connection;
  if (!matchMedia('(min-width:1008px) and (pointer:fine) and (prefers-reduced-motion:no-preference)').matches || (c && c.saveData)) return;
  var id = box.getAttribute('data-yt'), on = false;
  var io = new IntersectionObserver(function (es) {
    if (on || !es[0].isIntersecting) return;
    on = true; io.disconnect();
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&mute=1&controls=0&loop=1&playlist=' + id + '&playsinline=1&rel=0&disablekb=1&iv_load_policy=3&modestbranding=1&origin=' + encodeURIComponent(location.origin);
    f.title = 'Fitness 19 promo'; f.referrerPolicy = 'strict-origin-when-cross-origin'; f.tabIndex = -1; f.setAttribute('allow', 'autoplay; encrypted-media'); f.setAttribute('aria-hidden', 'true');
    f.addEventListener('load', function () { setTimeout(function () { box.classList.add('is-playing'); }, 1200); });
    box.appendChild(f);
  }, { rootMargin: '200px 0px' });
  io.observe(box);
})();

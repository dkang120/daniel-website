/* Preview-only measuring panel (?perf=1). Not shipped to the live site. */
(function () {
  /* preview host only: folder links need index.html there */
  if (/githack\.com$/.test(location.hostname)) {
    var fix = function () { [].forEach.call(document.querySelectorAll('a[href]'), function (a) {
      var h = a.getAttribute('href'); if (/^(https?:|mailto:|#)/.test(h)) return;
      var m = h.match(/^([^#?]*\/)(\?[^#]*)?(#.*)?$/); if (m) a.setAttribute('href', m[1] + 'index.html' + (m[2] || carry) + (m[3] || ''));
    }); if (/[?&]spec=0/.test(location.search)) [].forEach.call(document.querySelectorAll('script[type=speculationrules]'), function (n) { n.remove(); }); };
    var carry = (location.search.match(/perf=1/) ? '?perf=1' + (/spec=0/.test(location.search) ? '&spec=0' : '') : '');
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fix); else fix();
  }
  if (!/[?&]perf=1/.test(location.search)) return;
  var out = { cls: 0, loaf: 0, loafMs: 0 }, P = performance;
  function obs(type, fn) { try { new PerformanceObserver(function (l) { l.getEntries().forEach(fn); }).observe({ type: type, buffered: true }); } catch (e) {} }
  obs('paint', function (e) { if (e.name === 'first-contentful-paint') out.fcp = e.startTime; });
  obs('largest-contentful-paint', function (e) { out.lcp = e.startTime; });
  obs('layout-shift', function (e) { if (!e.hadRecentInput) out.cls += e.value; });
  obs('long-animation-frame', function (e) { out.loaf++; out.loafMs += Math.max(0, e.duration - 50);
    if (!out.top || e.duration > out.top.d) { var sc = (e.scripts || []).slice().sort(function (a, b) { return b.duration - a.duration; })[0]; out.top = { d: e.duration, s: sc ? (sc.sourceURL.split('/').pop().split('?')[0] + ' ' + (sc.invoker || '') + ' ' + Math.round(sc.duration) + 'ms') : 'render/paint' }; } });
  function f(n) { return n == null ? '–' : Math.round(n) + 'ms'; }
  function panel(lines) {
    var p = document.getElementById('perf-out') || document.body.appendChild(Object.assign(document.createElement('pre'), { id: 'perf-out' }));
    p.style.cssText = 'position:fixed;left:8px;bottom:8px;z-index:2147483647;margin:0;padding:10px 12px;background:#0f0f0f;color:#fff;font:11px/1.45 ui-monospace,monospace;border-radius:8px;white-space:pre;pointer-events:none';
    p.textContent = lines.join('\n');
  }
  function report(scroll) {
    var nav = P.getEntriesByType('navigation')[0] || {}, act = nav.activationStart || 0;
    var res = P.getEntriesByType('resource'), kb = 0, fontAt = null;
    res.forEach(function (r) { kb += (r.transferSize || r.encodedBodySize || 0); if (/heros-regular/.test(r.name)) fontAt = r.responseEnd; });
    var lines = [
      'PERF ' + (act > 0 ? 'prerendered' : 'normal load'),
      'first paint after click: ' + f(Math.max(0, (out.fcp || 0) - act)),
      'largest paint: ' + f(Math.max(0, (out.lcp || 0) - act)),
      'layout shift: ' + out.cls.toFixed(3),
      'heros font ready: ' + f(fontAt == null ? null : Math.max(0, fontAt - act)) + (fontAt != null && out.fcp != null ? (fontAt <= out.fcp ? ' (before first paint)' : ' (after first paint)') : ''),
      'requests: ' + res.length + ' · ' + Math.round(kb / 1024) + ' KB',
      'long frames (>50ms): ' + out.loaf + ' · blocking ' + Math.round(out.loafMs) + 'ms',
      'longest frame: ' + (out.top ? Math.round(out.top.d) + 'ms · ' + out.top.s : '–')
    ];
    if (scroll) { lines.push('scroll test: ' + scroll.fps + ' fps avg · ' + scroll.drop + ' dropped of ' + scroll.n + ' · worst ' + scroll.worst + 'ms'); lines = lines.concat(['video start when reached:'], startReport()); }
    panel(lines);
  }
  var vis = new Map(), started = new Map();
  function watchStarts() {
    [].forEach.call(document.querySelectorAll('video'), function (v) {
      vis.delete(v); started.delete(v);
      var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting && !vis.has(v)) vis.set(v, performance.now()); }); });
      io.observe(v);
      var t0 = v.currentTime;
      (function poll() { if (!started.has(v) && v.currentTime > t0 + 0.05 && !v.paused) started.set(v, performance.now()); if (!started.has(v)) setTimeout(poll, 30); })();
    });
  }
  function startReport() {
    var rows = [];
    vis.forEach(function (tv, v) {
      var name = (v.currentSrc || v.src).split('/').pop().split('?')[0].replace('.mp4', '');
      var ts = started.get(v);
      rows.push(name + ': ' + (ts == null ? 'not playing yet' : (ts <= tv ? 'already playing' : 'started ' + Math.round(ts - tv) + 'ms after it showed')));
    });
    return rows;
  }
  function scrollTest(done) {
    var t0 = 0, last = 0, n = 0, drop = 0, worst = 0, end = Math.min(document.documentElement.scrollHeight - innerHeight, 6000);
    window.scrollTo(0, 0);
    function tick(t) {
      if (!t0) { t0 = last = t; }
      var dt = t - last; last = t;
      if (n) { if (dt > 25) drop++; if (dt > worst) worst = dt; }
      n++;
      var k = Math.min(1, (t - t0) / 4000);
      window.scrollTo(0, end * (k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2));
      if (k < 1) requestAnimationFrame(tick);
      else { done({ fps: Math.round((n - 1) / ((t - t0) / 1000)), drop: drop, n: n - 1, worst: Math.round(worst) }); }
    }
    requestAnimationFrame(tick);
  }
  var CSS = {
    blend: '*{mix-blend-mode:normal!important}',
    anim: '*,*::before,*::after{animation-play-state:paused!important}',
    fx: '*{box-shadow:none!important;filter:none!important;backdrop-filter:none!important}'
  };
  function setMode(m) {
    var st = document.getElementById('perf-x') || document.head.appendChild(Object.assign(document.createElement('style'), { id: 'perf-x' }));
    st.textContent = m.split('+').map(function (k) { return CSS[k] || ''; }).join('');
    [].forEach.call(document.querySelectorAll('video'), function (v) {
      var off = /vid/.test(m) || (/vmm/.test(m) && v.hasAttribute('data-loop')) || (/vrec/.test(m) && v.closest('.rec'));
      if (off) { v.pause(); v.style.visibility = 'hidden'; } else v.style.visibility = '';
    });
  }
  function diag() {
    var modes = (location.search.match(/modes=([\w+,]+)/) || [0, 'base,blend,vid,anim,fx,blend+vid+anim+fx'])[1].split(','), rows = [], i = 0;
    (function next() {
      if (i >= modes.length) { setMode(''); panel(['Scrolling past the work videos', '(frames per second / dropped frames / slowest frame)'].concat(rows)); return; }
      var m = modes[i++]; var cm = m.match(/^calm(\w+)/); if (cm && window.__calm) { window.__calm(cm[1]); setMode(''); } else setMode(m === 'base' ? '' : m);
      setTimeout(function () { scrollTest(function (r) { rows.push((m === 'base' ? 'as is' : /^calm/.test(m) ? ({ off: 'today', scroll: 'with fix', row: 'one row at a time' })[m.slice(4)] : m + ' off') + ': ' + r.fps + ' fps / ' + r.drop + ' of ' + r.n + ' / ' + r.worst + 'ms'); panel(['DIAG running ' + i + '/' + modes.length].concat(rows)); setTimeout(next, 400); }); }, 500);
    })();
  }
  function hoverTest() {
    var a = document.querySelector('#p-jc a.proj__a') || document.querySelector('a.proj__a');
    if (!a) return panel(['no tile']);
    a.scrollIntoView({ block: 'center' });
    function run(on, done) {
      var t0 = 0, last = 0, n = 0, drop = 0, worst = 0, k = 0, tg = 0;
      function tick(t) {
        if (!t0) t0 = last = t;
        var dt = t - last; last = t; if (n) { if (dt > 25) drop++; if (dt > worst) worst = dt; } n++;
        if (on && t - tg > 600) { tg = t; k++; a.style.transform = k % 2 ? 'scale(1.015)' : ''; }
        if (t - t0 < 4800) requestAnimationFrame(tick); else { a.style.transform = ''; done({ fps: Math.round((n - 1) / ((t - t0) / 1000)), drop: drop, n: n - 1, worst: Math.round(worst) }); }
      }
      requestAnimationFrame(tick);
    }
    setTimeout(function () {
      var vs = [].map.call(a.querySelectorAll('video'), function (v) { return v.paused ? 'paused' : 'playing'; }).join(',');
      run(false, function (r1) { run(true, function (r2) {
        panel(['Hovering a playing work tile (videos: ' + (vs || 'none') + ')', '(frames per second / dropped / slowest)',
          'no hover: ' + r1.fps + ' fps / ' + r1.drop + ' of ' + r1.n + ' / ' + r1.worst + 'ms',
          'grow 1.5% on and off: ' + r2.fps + ' fps / ' + r2.drop + ' of ' + r2.n + ' / ' + r2.worst + 'ms']);
      }); });
    }, 1500);
  }
  function go() {
    if (/[?&]hover=1/.test(location.search)) return setTimeout(hoverTest, 600);
    report();
    if (/[?&]scroll=1/.test(location.search)) setTimeout(function () { watchStarts(); scrollTest(function (r) { setTimeout(function () { report(r); }, 1500); }); }, 600);
    if (/[?&]diag=1/.test(location.search)) setTimeout(diag, 600);
  }
  function whenShown(fn) { if (document.prerendering) document.addEventListener('prerenderingchange', function () { setTimeout(fn, 1200); }, { once: true }); else fn(); }
  if (document.readyState === 'complete') whenShown(function () { setTimeout(go, 1500); });
  else addEventListener('load', function () { whenShown(function () { setTimeout(go, 1500); }); });
})();

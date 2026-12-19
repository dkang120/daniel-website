/* Premium pass preview (2026-12-19): turns ideas 2–8 on as html classes, with a small switch panel.
   Choice comes from ?p=2,3,4 (or ?p=none), then the last choice made on the panel, else all on. */
(function () {
  var ALL = ['2','3','4','5','6','7','8'];
  var NAMES = {2:'lighter header',3:'calmer hero',4:'no accent colour',5:'uppercase labels',6:'tighter type',7:'case pages',8:'finishing touches'};
  var root = document.documentElement, on;
  var q = (location.search.match(/[?&]p=([^&]*)/) || [])[1];
  try { if (q !== undefined) { on = q === 'none' ? [] : decodeURIComponent(q).split(/[,\s]+/).filter(function (n) { return ALL.indexOf(n) > -1; }); localStorage.setItem('dk_pv', on.join(',')); }
        else { var s = localStorage.getItem('dk_pv'); on = s === null ? ALL.slice() : (s ? s.split(',') : []); } } catch (e) { on = ALL.slice(); }
  function apply() { ALL.forEach(function (n) { root.classList.toggle('pv' + n, on.indexOf(n) > -1); }); }
  apply();

  document.addEventListener('DOMContentLoaded', function () {
    /* links: the preview host has no folder index pages, so point folder links at index.html */
    if (/githack|statically|jsdelivr/.test(location.host)) {
      Array.prototype.forEach.call(document.querySelectorAll('a[href]'), function (a) {
        var h = a.getAttribute('href'); if (/^(https?:|mailto:|#)/.test(h)) return;
        var m = h.match(/^([^#?]*\/)([#?].*)?$/); if (m) a.setAttribute('href', m[1] + 'index.html' + (m[2] || ''));
        else if (h === './' || h === '.') a.setAttribute('href', 'index.html');
      });
    }
    /* 3: keep a space where the stat labels break, so they read as one line when the break is hidden */
    Array.prototype.forEach.call(document.querySelectorAll('.ey-proof .lbl br'), function (br) { br.before(document.createTextNode(' ')); });
    /* 7: role · dates · place row on case pages, built from the existing meta lines */
    var top = document.querySelector('.is-case .cz__info');
    if (top && !top.querySelector('.pv-meta')) {
      var metas = top.querySelectorAll('.cz__meta'), vals = [];
      Array.prototype.forEach.call(metas, function (p) { Array.prototype.forEach.call(p.children, function (c) { vals.push(c.textContent.trim()); }); });
      var keys = ['Role', 'When', 'Where', 'With'], dl = document.createElement('dl'); dl.className = 'pv-meta';
      vals.slice(0, 4).forEach(function (v, i) { var d = document.createElement('div'); d.innerHTML = '<dt></dt><dd></dd>'; d.firstChild.textContent = keys[i]; d.lastChild.textContent = v; dl.appendChild(d); });
      var lede = top.querySelector('.cz__lede'); if (lede) lede.after(dl);
    }
    /* 8: thin scroll line on the right edge */
    var bar = document.createElement('div'); bar.className = 'pv-progress'; bar.setAttribute('aria-hidden', 'true'); bar.innerHTML = '<i></i>';
    document.body.appendChild(bar); var fill = bar.firstChild, t;
    function prog() { var h = document.documentElement.scrollHeight - innerHeight; fill.style.transform = 'scaleY(' + (h > 0 ? Math.min(1, scrollY / h) : 0) + ')'; bar.classList.add('is-on'); clearTimeout(t); t = setTimeout(function () { bar.classList.remove('is-on'); }, 400); }
    addEventListener('scroll', prog, { passive: true }); prog();
    /* switch panel */
    var p = document.createElement('div'); p.className = 'pv-panel'; p.setAttribute('aria-label', 'Preview switches');
    p.innerHTML = '<b><span>preview · ideas</span><button type="button" aria-label="Hide switches">–</button></b>';
    ALL.forEach(function (n) {
      var l = document.createElement('label'); l.innerHTML = '<input type="checkbox"> <span></span>';
      l.lastChild.textContent = n + ' · ' + NAMES[n]; var c = l.firstChild; c.checked = on.indexOf(n) > -1;
      c.addEventListener('change', function () { on = ALL.filter(function (k) { return k === n ? c.checked : on.indexOf(k) > -1; }); try { localStorage.setItem('dk_pv', on.join(',')); } catch (e) {} apply(); });
      p.appendChild(l);
    });
    var btn = p.querySelector('button'); function setMin(m) { p.classList.toggle('is-min', m); btn.textContent = m ? '+' : '–'; try { localStorage.setItem('dk_pv_min', m ? '1' : '0'); } catch (e) {} }
    try { if (localStorage.getItem('dk_pv_min') === '1' || /[?&]min=1/.test(location.search)) setMin(true); } catch (e) {}
    btn.addEventListener('click', function () { setMin(!p.classList.contains('is-min')); });
    document.body.appendChild(p);
  });
})();

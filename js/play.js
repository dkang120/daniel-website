/* PREVIEW ONLY: playful Values ideas. ?play=flip | deck | board | deal (add &hold=1 to freeze a state for screenshots). */
(function () {
  var m = (location.search.match(/[?&]play=(\w+)/) || [])[1]; if (!m) return;
  var hold = /[?&]hold=1/.test(location.search);
  var ol = document.querySelector('.ey-cv .cv'); if (!ol) return;
  var lis = [].slice.call(ol.children);
  var keys = ['bold', 'grateful', 'least important', 'humble', 'wealth', 'mistakes', 'within', 'say yes', 'start today', 'your path', 'pray', 'pain'];
  var css = document.createElement('style'); var ease = 'cubic-bezier(.22,1,.36,1)';
  css.textContent = [
    /* shared */
    '.cv[data-play] li{position:relative}','.ey-cv{overflow-x:clip}',
    '.cvk{font-size:44px;line-height:46px;letter-spacing:-1.4px;color:var(--ink)}',
    /* flip: front = number + keyword, back = the full line on black */
    '.cv[data-play=flip] li{padding:0!important;background:none!important;perspective:1200px;cursor:pointer}',
    '.cvf{position:relative;width:100%;min-height:220px;transform-style:preserve-3d;transition:transform .7s ' + ease + '}',
    '.cvf>div{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:space-between;padding:22px 24px 26px;border-radius:12px;backface-visibility:hidden}',
    '.cvf__a{background:#efefef}.cvf__b{background:#111;color:#fff;transform:rotateY(180deg)}',
    '.cvf__b p{color:#fff!important}.cvf__b .lbl{color:#8a8a8a}',
    '.cv[data-play=flip] li:hover .cvf,.cv[data-play=flip] li.on .cvf,.cv[data-play=flip] li:focus-within .cvf{transform:rotateY(180deg)}',
    /* deck: one stack, click to send the top card to the back */
    '.cv[data-play=deck]{display:block!important;position:relative;height:420px;max-width:560px;margin:64px auto 0!important}',
    '.cv[data-play=deck] li{position:absolute!important;inset:0;min-height:0!important;box-shadow:0 1px 0 rgba(0,0,0,.04),0 18px 40px rgba(0,0,0,.08);transition:transform .6s ' + ease + ',opacity .4s;cursor:pointer}',
    '.cv[data-play=deck] p{font-size:34px!important;line-height:40px!important;letter-spacing:-1px!important;max-width:14em!important}',
    '.cv[data-play=deck] li.out{transform:translate(120%,-6%) rotate(14deg)!important;opacity:0}',
    '.cvd{display:flex;justify-content:space-between;align-items:center;max-width:560px;margin:20px auto 0}',
    '.cvd button{font:inherit;font-family:var(--mono);font-size:12px;letter-spacing:.02em;text-transform:uppercase;background:none;border:0;border-bottom:1px solid currentColor;padding:0 0 2px;cursor:pointer;color:var(--ink)}',
    /* board: cards laid loose, each one can be dragged */
    '.cv[data-play=board]{gap:28px!important}',
    '.cv[data-play=board] li{touch-action:none;cursor:grab;transition:box-shadow .3s,transform .5s ' + ease + ';will-change:transform}',
    '.cv[data-play=board] li.drag{cursor:grabbing;transition:box-shadow .3s;box-shadow:0 24px 50px rgba(0,0,0,.16);z-index:5}',
    /* deal: cards start in one rotated pile and deal out into the grid */
    '.cv[data-play=deal] li{transition:transform .9s ' + ease + ',opacity .5s}',
    '@media (prefers-reduced-motion:reduce){.cv[data-play] li,.cvf{transition:none!important}}'
  ].join('\n');
  document.head.appendChild(css);
  ol.setAttribute('data-play', m);
  function rnd(i, a) { var x = Math.sin(i * 91.7 + 3.1) * 10000; return ((x - Math.floor(x)) * 2 - 1) * a; }

  if (m === 'flip') lis.forEach(function (li, i) {
    var n = li.querySelector('.cv__n').outerHTML, p = li.querySelector('p').outerHTML;
    li.tabIndex = 0;
    li.innerHTML = '<div class="cvf"><div class="cvf__a">' + n + '<span class="cvk">' + keys[i] + '</span></div><div class="cvf__b">' + n + p + '</div></div>';
    li.addEventListener('click', function () { li.classList.toggle('on'); });
    if (hold && i === 1) li.classList.add('on');
  });

  if (m === 'deck') {
    var order = lis.slice(), lock = false;
    var bar = document.createElement('div'); bar.className = 'cvd';
    bar.innerHTML = '<span class="lbl cvd__c">01 / 12</span><button type="button">next value →</button>';
    ol.after(bar);
    function lay() { order.forEach(function (li, k) {
      li.style.zIndex = 20 - k;
      li.style.transform = 'translateY(' + Math.min(k, 3) * 14 + 'px) scale(' + (1 - Math.min(k, 3) * .03) + ') rotate(' + (k ? rnd(lis.indexOf(li), 3) : 0) + 'deg)';
      li.style.opacity = k > 3 ? 0 : 1;
    }); bar.querySelector('.cvd__c').textContent = ('0' + (lis.indexOf(order[0]) + 1)).slice(-2) + ' / 12'; }
    function next() { if (lock) return; lock = true; var top = order.shift(); top.classList.add('out');
      setTimeout(function () { top.classList.remove('out'); order.push(top); lay(); lock = false; }, 420); }
    lay(); ol.addEventListener('click', next); bar.querySelector('button').addEventListener('click', next);
  }

  if (m === 'board') lis.forEach(function (li, i) {
    var r = rnd(i, 2.5), x = 0, y = 0, sx, sy;
    li.style.transform = 'rotate(' + r + 'deg)';
    li.addEventListener('pointerdown', function (e) { sx = e.clientX - x; sy = e.clientY - y; li.setPointerCapture(e.pointerId); li.classList.add('drag'); li.style.transform = 'translate(' + x + 'px,' + y + 'px) rotate(0deg) scale(1.03)'; });
    li.addEventListener('pointermove', function (e) { if (!li.classList.contains('drag')) return; x = e.clientX - sx; y = e.clientY - sy; li.style.transform = 'translate(' + x + 'px,' + y + 'px) rotate(0deg) scale(1.03)'; });
    function up() { if (!li.classList.contains('drag')) return; li.classList.remove('drag'); li.style.transform = 'translate(' + x + 'px,' + y + 'px) rotate(' + r + 'deg)'; }
    li.addEventListener('pointerup', up); li.addEventListener('pointercancel', up);
  });

  if (m === 'deal') {
    var box = ol.getBoundingClientRect(), cx = box.left + box.width / 2, cy = box.top + 160;
    lis.forEach(function (li, i) { var b = li.getBoundingClientRect();
      li.style.transition = 'none';
      li.style.transform = 'translate(' + (cx - b.left - b.width / 2) + 'px,' + (cy - b.top - b.height / 2) + 'px) rotate(' + rnd(i, 8) + 'deg)';
      li.style.zIndex = 12 - i; });
    if (hold) return;
    var go = function () { lis.forEach(function (li, i) { setTimeout(function () { li.style.transition = ''; li.style.transform = ''; }, 120 + i * 70); }); };
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); requestAnimationFrame(function () { requestAnimationFrame(go); }); } }, { threshold: .2 });
    io.observe(ol);
  }
})();

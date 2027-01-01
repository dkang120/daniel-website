// Link preview pictures for the site, TMU and Fitness 19, 1200 x 630. Run from the repo root: node tools/open/og.js
// TMU: the "students visiting a firm" photo. Fitness 19: the two tiles from Home, drawn with the site's own CSS.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), os = require('os');
const R = path.resolve(__dirname, '..', '..');
const shell = body => `<!doctype html><link rel="stylesheet" href="file://${R}/css/open.css"><style>html,body{margin:0;width:1200px;height:630px;overflow:hidden;background:#fcfcfb}${body.css}</style>${body.html}`;
const pages = {
  // the default preview: og-v6.jpg with its one line redrawn (it said "who can close")
  'images/og-v7.jpg': { css: 'img{width:1200px;height:630px}p{position:absolute;left:572px;top:156px;width:600px;height:50px;background:#fff;font-size:30.5px;line-height:48px;letter-spacing:0;color:#111;white-space:nowrap}', html: `<img src="file://${R}/images/og-v6.jpg"><p>social media marketer who can sell.</p>` },
  'images/og-tmu.jpg': { css: 'img{width:1200px;height:630px;object-fit:cover;object-position:50% 70%}', html: `<img src="file://${R}/images/case-tmu-3.webp">` },
  'images/og-f19.jpg': { css: '.tw{height:630px;gap:0}.tw>*{padding:44px 48px}.tw b{font-size:380px}.tw p{font-size:40px}', html: '<div class="tw"><div style="--n:4"><p>in the club</p><b>#1</b></div><div class="on" style="--n:5"><p>sold in December</p><b>35</b></div></div>' },
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const tmp = path.join(os.tmpdir(), 'og-page.html');   // a file page may load the repo's css, font and photo
  for (const [out, body] of Object.entries(pages)) { if (process.argv[2] && !out.includes(process.argv[2])) continue; fs.writeFileSync(tmp, shell(body)); await p.goto('file://' + tmp, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300); await p.screenshot({ path: path.join(R, out), type: 'jpeg', quality: 86 }); console.log(out); }
  await b.close();
})();

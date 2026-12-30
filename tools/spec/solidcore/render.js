// Renders the [solidcore] posters. From the repo root: node tools/spec/solidcore/render.js <photo folder> <out folder>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const http = require('http');
const photos = process.argv[2];
const out = process.argv[3];

(async () => {
  const server = http.createServer((req, res) => {
    const url = req.url.split('?')[0];
    const file = url.startsWith('/x/') ? path.join(photos, url.slice(3)) : '.' + url;
    if (!fs.existsSync(file)) { res.statusCode = 404; return res.end(); }
    res.end(fs.readFileSync(file));
  }).listen(8124);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 2700, height: 2400 } });
  page.on('response', (r) => { if (r.status() > 399) console.log(r.status(), r.url()); });
  for (const name of ['posters', 'mat']) {
    await page.goto('http://localhost:8124/tools/spec/solidcore/' + name + '.html');
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(400);
    for (const el of await page.$$('.p')) await el.screenshot({ path: path.join(out, (await el.getAttribute('id')) + '.png') });
  }
  await browser.close();
  server.close();
})();

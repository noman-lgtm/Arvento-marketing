// Render every creative HTML in this folder to a 1080x1350 PNG in the parent folder.
// Run: node render.js   (needs Playwright with Chromium)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const files = fs.readdirSync(__dirname).filter(f => /^\d\d-.*\.html$/.test(f)).sort();
  for (const f of files) {
    await page.goto('file://' + path.join(__dirname, f));
    await page.evaluate(() => document.fonts.ready);
    const out = path.join(__dirname, '..', f.replace('.html', '.png'));
    await page.screenshot({ path: out });
    console.log('rendered', path.basename(out));
  }
  await browser.close();
})();

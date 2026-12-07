// Renders the sticker pack to PNG.  Usage: python3 build.py && node render.js
// export/hangin-rescue-london-sticker-sheet.png  - composed sheet (4000x4000)
// export/individual/<name>.png              - each die-cut sticker, transparent, 3x
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const url = (f) => 'file://' + path.join(__dirname, f);
  const ready = async (page) => {
    await page.waitForLoadState('networkidle');
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
  };

  let page = await browser.newPage({ viewport: { width: 2000, height: 2000 }, deviceScaleFactor: 2 });
  await page.goto(url('sheet.html'));
  await ready(page);
  await page.locator('#sheet').screenshot({ path: path.join(__dirname, 'export/hangin-rescue-london-sticker-sheet.png') });
  await page.close();

  page = await browser.newPage({ viewport: { width: 2060, height: 1200 }, deviceScaleFactor: 3 });
  await page.goto(url('singles.html'));
  await ready(page);
  for (const el of await page.locator('svg.sticker').all()) {
    const id = await el.getAttribute('id');
    await el.screenshot({ path: path.join(__dirname, `export/individual/${id}.png`), omitBackground: true });
  }
  await browser.close();
  console.log('done');
})();

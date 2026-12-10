#!/usr/bin/env node
// Render an HTML or SVG file to PNG at an exact pixel size with Playwright.
//
//   node tools/render_asset.js <input.html|svg> <output.png> <width> <height> [scale] [transparent]
//
// <width> and <height> are CSS pixels; [scale] (default 1) multiplies the output pixels, so an SVG sized in
// inches (96 CSS px per inch) renders sharp at 2 for 192 px per inch. [transparent] set to 1 leaves the
// page background out, for a print preview that sits on whatever paper it is placed on.
//
// Cloud sessions have Chromium preinstalled; locally run `npm i playwright`.
const path = require('path');

async function main() {
  const [input, output, w, h, scale, transparent] = process.argv.slice(2);
  if (!input || !output || !w || !h) {
    console.error('usage: render_asset.js <input.html|svg> <output.png> <width> <height>');
    process.exit(1);
  }
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: Number(w), height: Number(h) }, deviceScaleFactor: Number(scale || 1) });
  await page.goto('file://' + path.resolve(input));
  await page.evaluate(() => document.fonts && document.fonts.ready);
  const omitBackground = transparent === '1';
  await page.screenshot({ path: output, omitBackground, clip: { x: 0, y: 0, width: Number(w), height: Number(h) } });
  await browser.close();
  console.log('wrote', output);
}

main().catch((e) => { console.error(e); process.exit(1); });

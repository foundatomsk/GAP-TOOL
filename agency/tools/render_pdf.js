#!/usr/bin/env node
// Render an HTML file to a PDF with Playwright (Chromium), honouring @page CSS.
//
//   node tools/render_pdf.js <input.html> <output.pdf> [width] [height]
//
// Width/height default to "8.5in" / "11in"; pass e.g. 11in 8.5in for landscape.
const path = require('path');

async function main() {
  const [input, output, w = '8.5in', h = '11in'] = process.argv.slice(2);
  if (!input || !output) {
    console.error('usage: render_pdf.js <input.html> <output.pdf> [width] [height]');
    process.exit(1);
  }
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input));
  await page.evaluate(() => document.fonts && document.fonts.ready);
  await page.pdf({ path: output, width: w, height: h, printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await browser.close();
  console.log('wrote', output);
}

main().catch((e) => { console.error(e); process.exit(1); });

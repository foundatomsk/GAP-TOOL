#!/usr/bin/env node
// Render an HTML page's CSS animations to an MP4 reel (and a cover PNG).
//
//   node tools/render_reel.js <input.html> <output.mp4> [seconds=6] [fps=30] [width=1080] [height=1920]
//
// Every CSS animation on the page is paused and seeked frame by frame, so the
// output is deterministic whatever the machine's speed. Frames go through ffmpeg
// (H.264, yuv420p, the Instagram Reels profile). The last frame is also written
// next to the video as <output>-cover.png (1080 x 1920, the queue's reel cover).
const path = require('path');
const fs = require('fs');
const os = require('os');
const { spawnSync } = require('child_process');

async function main() {
  const [input, output, s = '6', f = '30', w = '1080', h = '1920'] = process.argv.slice(2);
  if (!input || !output) { console.error('usage: render_reel.js <input.html> <output.mp4> [seconds] [fps] [w] [h]'); process.exit(1); }
  const seconds = Number(s), fps = Number(f), width = Number(w), height = Number(h);
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(input));
  await page.evaluate(() => document.fonts && document.fonts.ready);
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'reel-'));
  const frames = Math.round(seconds * fps);
  for (let i = 0; i < frames; i++) {
    const t = (i / fps) * 1000;
    await page.evaluate((ms) => {
      document.getAnimations().forEach((a) => { a.pause(); a.currentTime = ms; });
    }, t);
    await page.screenshot({ path: path.join(dir, `f${String(i).padStart(5, '0')}.png`) });
  }
  fs.copyFileSync(path.join(dir, `f${String(frames - 1).padStart(5, '0')}.png`), output.replace(/\.mp4$/, '') + '-cover.png');
  await browser.close();
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(fps), '-i', path.join(dir, 'f%05d.png'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-crf', '20', '-movflags', '+faststart', output], { stdio: 'inherit' });
  fs.rmSync(dir, { recursive: true, force: true });
  if (r.status !== 0) process.exit(r.status || 1);
  console.log('wrote', output, `(${frames} frames, ${seconds}s at ${fps} fps)`);
}

main().catch((e) => { console.error(e); process.exit(1); });

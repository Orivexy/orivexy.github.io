async (page) => {
  // Renders _src/portada_animada.html frame by frame (all CSS animations paused and moved to each instant), so the
  // GIF is exact and repeatable. Needs a server at the ECOMERCE folder:  python -m http.server 8766 --bind 127.0.0.1
  // Then:  python orivexy.github.io/_src/portada_gif.py
  const out = 'C:/Users/Butanero Disléxico/Desktop/ECOMERCE/output/portada_gif/';
  const fps = 20, segundos = 6, total = fps * segundos;
  await page.setViewportSize({ width: 1200, height: 600 });
  await page.goto('http://127.0.0.1:8766/orivexy.github.io/_src/portada_animada.html?v=' + Date.now(), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  for (let i = 0; i < total; i++) {
    const t = (i * 1000) / fps;
    await page.evaluate((t) => { for (const a of document.getAnimations()) { a.pause(); a.currentTime = t; } }, t);
    await page.screenshot({ path: out + 'f' + String(i).padStart(3, '0') + '.png' });
  }
  return total;
}

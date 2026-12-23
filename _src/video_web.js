// The 15 s video of the price section, one per language, and the 1200x630 sharing picture.
//   node _src/video_web.js <playwright-core> <chrome-headless-shell.exe> <en|es|ca> <frames folder> <from> <to>
//   node _src/video_web.js <playwright-core> <chrome-headless-shell.exe> og
// It reuses the promo project of the module (orivexy-pagos-wt/assets/brand/_src/gif_promocional/gif_v4.html): English as
// it is; Spanish and Catalan with their own titles and the Spanish screenshots of img/raw. Frames → video: see README.
const fs = require('fs'), path = require('path');
const { chromium } = require(process.argv[2]);
const [, , , exe, lang, out, from, to] = process.argv;
const web = path.resolve(__dirname, '..'), brand = path.resolve(web, '../orivexy-pagos-wt/assets/brand');
const T = {
  es: { quote: '“Hemos cambiado|de banco.”', mail: 'En el correo del proveedor', cert: 'En el certificado del banco', line: 'Paga a quien toca.',
    h: ['¿Otra cuenta? Parado.', 'Firman dos personas.', 'Y queda autorizado.', 'Todos los pagos, a la vista.'] },
  ca: { quote: '“Hem canviat|de banc.”', mail: 'Al correu del proveïdor', cert: 'Al certificat del banc', line: 'Paga a qui toca.',
    h: ['Un altre compte? Aturat.', 'Signen dues persones.', 'I queda autoritzat.', 'Tots els pagaments, a la vista.'] },
};
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
function scene(html, t) {
  const S = [
    `{ t: 4.05, img: "ticket_incidencia_pantalla", h: "${t.h[0]}", bg: "#FBEBED", f: [440, 480], z: 1.6 }`,
    `{ t: 6.9, img: "ticket_firmas_cabecera", h: "${t.h[1]}", bg: "#FFF5DF", f: [430, 300], z: 1.7 }`,
    `{ t: 9.4, img: "ticket_autorizado", h: "${t.h[2]}", bg: "#E6F5EF", f: [430, 290], z: 1.7 }`,
    `{ t: 11.8, img: "tablero", h: "${t.h[3]}", bg: "#EAF1F8", f: [520, 330], z: 1.25 }`];
  const must = (s, a, b) => { if (!s.includes(a)) throw new Error('not found: ' + a); return s.replace(a, b); };
  html = html.replace(/const ESCENAS = \[[\s\S]*?\n\];/, 'const ESCENAS = [' + S.join(',\n') + '];');
  html = must(html, '“We have changed|our bank account.”', t.quote);
  html = must(html, 'In the supplier’s email', t.mail);
  html = must(html, 'In the bank certificate', t.cert);
  html = must(html, 'ES97 7031 0101 1710 0020 0031', 'ES37 7031 0202 0910 0020 0042');
  html = must(html, 'Pay the right account. Every time.', t.line);
  // The screenshots are 2880x1800: the window shows their top 16:9.
  return must(html, '.lienzo img { position: absolute; left: 0; top: 0; width: 1600px; height: 900px; display: block; }',
    '.lienzo { overflow: hidden; } .lienzo img { position: absolute; left: 0; top: 0; width: 1600px; height: 1000px; display: block; }');
}
(async () => {
  const b = await chromium.launch({ executablePath: exe });
  if (lang === 'og') {
    for (const l of ['en', 'es', 'ca']) {
      const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
      await p.goto('file:///' + path.join(__dirname, 'og.html').replace(/\\/g, '/') + '?' + l);
      await p.evaluate(() => document.fonts.ready);
      await p.waitForTimeout(400);
      await p.screenshot({ path: path.join(web, `img/v2/og-${l}.jpg`), type: 'jpeg', quality: 88 });
    }
    return b.close();
  }
  const page = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 / 3 });
  page.on('pageerror', (e) => console.error('ERROR', e.message));
  await page.route('**/*', (r) => {
    const url = decodeURIComponent(new URL(r.request().url()).pathname);
    let f = path.join(brand, url);
    const shot = url.match(/capturas\/(.+)\.png$/);
    if (shot && lang !== 'en') f = path.join(web, 'img/raw', shot[1] + '.png');
    let body = fs.readFileSync(f);
    if (url.endsWith('gif_v4.html') && lang !== 'en') body = scene(body.toString('utf8'), T[lang]);
    return r.fulfill({ body, contentType: types[path.extname(f)] || 'application/octet-stream' });
  });
  await page.goto('http://gif.local/_src/gif_promocional/gif_v4.html');
  await page.evaluate(() => window.listo);
  for (let i = Number(from); i < Number(to); i++) {
    await page.evaluate((t) => window.render(t), i / 25);
    await page.screenshot({ type: 'jpeg', quality: 95, path: `${out}/f_${String(i).padStart(4, '0')}.jpg` });
  }
  await b.close();
})().catch((e) => { console.error(e); process.exit(1); });

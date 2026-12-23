// simge/ içindeki ikonları çizer. Playwright ister. Kullanım: node tools/simge/uret.js [gol]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const gol = process.argv[2] || 'torino', hedef = path.join(__dirname, '../../simge');
// ad, piksel, çizime verilen figür genişliği ve yeri (w, cy, cx)
const BOY = [
  ['simge-512', 512], ['simge-192', 192], ['apple-touch-icon', 180],
  ['simge-maskable-512', 512, 660, 500],     // Android daire keser: figür ortadaki güvenli alanda
  ['favicon-64', 64, 1330, 640, 690],        // sekmede yalnızca vuran ayak, top ve gövde
];
(async () => {
  const b = await chromium.launch(), kod = fs.readFileSync(path.join(__dirname, 'ciz.js'), 'utf8') + ';window.yap=yap';
  for (const [ad, px, ...yer] of BOY) {
    const p = await b.newPage();
    await p.addScriptTag({ content: kod });
    const d = await p.evaluate(([gol, px, yer]) => {
      const kucult = (c, n) => { const k = document.createElement('canvas'); k.width = k.height = n; const x = k.getContext('2d', { alpha: false }); x.imageSmoothingQuality = 'high'; x.drawImage(c, 0, 0, n, n); return k; };
      let c = yap(gol, ...yer);
      while (c.width / 2 >= px) c = kucult(c, c.width / 2);
      return kucult(c, px).toDataURL();
    }, [gol, px, yer]);
    fs.writeFileSync(path.join(hedef, ad + '.png'), Buffer.from(d.split(',')[1], 'base64'));
    await p.close();
  }
  await b.close();
})();

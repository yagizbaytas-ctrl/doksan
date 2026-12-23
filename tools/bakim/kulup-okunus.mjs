// Kulüplerin okunduğu gibi yazılışlarını bankadaki her soruya takma ad olarak ekler (ikinci kez çalışınca bir şey değişmez).
//   node tools/bakim/kulup-okunus.mjs
import fs from 'node:fs';
import { bankaOku, bankaYaz } from '../bank/lib/banka.mjs';
import { norm } from '../bank/lib/tr.mjs';
const yol = new URL('../../index.html', import.meta.url), s = fs.readFileSync(yol, 'utf8'), B = bankaOku(s);
const EK = {
  'Leicester City': 'lester|leyster', 'Newcastle United': 'nivkasıl|niyukasıl|nivkastıl', Tottenham: 'tottınım|totınım', Southampton: 'sautempton|sauthemptın',
  Burnley: 'börnli|barnli', Bournemouth: 'bornmut|burnmut', 'Leeds United': 'lids|liids', Middlesbrough: 'midılsbro|midilsbro', PSG: 'pesege|paris sen jermen',
  Celtic: 'seltik', Feyenoord: 'feynord|feynort', 'Al-Nassr': 'al nasr|el nasr', Montpellier: 'monpelye|monpeliye', Auxerre: 'okser|oser',
  'Crystal Palace': 'kristal palas|kristal peles', 'LA Galaxy': 'galaksi|la galaksi',
};
let n = 0;
for (const q of B) {
  const var_ = new Set(q.a.flatMap(a => a.split('|').map(norm)));
  q.a = q.a.map(a => {
    const ek = (EK[a.split('|')[0]] || '').split('|').filter(x => x && !var_.has(norm(x)));
    n += ek.length; return [a, ...ek].join('|');
  });
}
fs.writeFileSync(yol, bankaYaz(s, B)); console.log(`${n} takma ad eklendi`);

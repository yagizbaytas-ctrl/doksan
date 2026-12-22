// 5 kademenin hepsi dolabilsin diye 5'ten az cevabı olan soruları bankadan çıkarır (yerlerine sorular/binlik-2.txt ve sirali-4.txt geldi).
//   node tools/bakim/bescevap.mjs      (iki kez çalıştırmak zararsız)
import fs from 'node:fs';
import { bankaOku, bankaYaz } from '../bank/lib/banka.mjs';
const F = new URL('../../index.html', import.meta.url), html = fs.readFileSync(F, 'utf8'), B = bankaOku(html);
const kaleci = B.find(p => p.id === 'gkucl');   // eksik 5. cevap: Hapoel Tel Aviv - Lyon, 29 Eylül 2010
if (kaleci && !kaleci.a.some(a => a.startsWith('Vincent Enyeama'))) { kaleci.a.splice(3, 0, 'Vincent Enyeama|enyeama'); kaleci.r.splice(3, 0, 75); }
const kalan = B.filter(p => p.a.length >= 5);
fs.writeFileSync(F, bankaYaz(html, kalan));
console.log(`${B.length - kalan.length} soru çıktı, ${kalan.length} kaldı`);

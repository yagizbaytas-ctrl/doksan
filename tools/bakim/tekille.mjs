// Bankadaki tekrar soruları tek soruda birleştirir (bir kez çalıştırılır, ikinci çalıştırmada bir şey yapmaz).
//   node tools/bakim/tekille.mjs
import fs from 'node:fs';
import { bankaOku, bankaYaz } from '../bank/lib/banka.mjs';
import { norm } from '../bank/lib/tr.mjs';
const F = new URL('../../index.html', import.meta.url), html = fs.readFileSync(F, 'utf8'), B = bankaOku(html), G = Object.fromEntries(B.map(p => [p.id, p]));
// silinen = kalan. Kalan sorunun puanları korunur; silinendeki takma adlar ve eksik cevaplar ona eklenir.
const CIFT = `hagi=kr-hagi zidane=kr-zidane messi=kr-messi zlatan=kr-zlatan terim=kh-terim trspain=lu-ES1-tur cr7=kr-cr7 pirlo=kr-pirlo rvp=kr-rvp
torres=kr-torres conte=kh-conte henry=kr-henry anelka=kr-anelka ozil=kr-ozil sneijder=kr-sneijder ronaldinho=kr-dinho robertoc=kr-rcarlos ancelotti=kh-ancelotti
dimaria=kr-dimaria lukaku=kr-lukaku trbvb=eu-ku-16-tür emre=kr-emre arda=kr-arda drogba=kr-drogba dzeko=kr-dzeko quaresma=kr-quaresma beckham=kr-beckham
burak=kr-burak hakanc=kr-calhanoglu r9=kr-r9 etoo=kr-etoo icardi=kr-icardi gs2000=kd-gs-2000 plgb=eu-kral-GB1 tr2002=kd-tr-2002 liv2005=kd-liverpool-05 mu1999=kd-mu-99
kd-CL-2022=kd-GB1-2022 kd-CL-2023=kd-ES1-2023 kd-CL-2016=kd-ES1-2016 kd-CL-2012=kd-L1-2012 kd-CL-2019=kd-L1-2019 kd-CL-2024=kd-FR1-2024 kd-CL-2014=kd-ES1-2014`.split(/\s+/).map(x => x.split('='));
const uc = 'Lig, kupa ve Şampiyonlar Ligi', METIN = {   // aynı takım, aynı sezon: lig ve ŞL soruları tek soru oldu
  'kd-GB1-2022': ['2022–23 sezonunda üçleme yapan Manchester City kadrosundan bir futbolcu', uc],
  'kd-L1-2012': ['2012–13 sezonunda üçleme yapan Bayern Münih kadrosundan bir futbolcu', uc],
  'kd-L1-2019': ['2019–20 sezonunda üçleme yapan Bayern Münih kadrosundan bir futbolcu', uc],
  'kd-FR1-2024': ['2024–25 sezonunda üçleme yapan PSG kadrosundan bir futbolcu', uc],
  'kd-ES1-2014': ['2014–15 sezonunda üçleme yapan Barcelona kadrosundan bir futbolcu', uc],
  'kd-ES1-2023': ["2023–24 sezonunda La Liga'yı ve Şampiyonlar Ligi'ni kazanan Real Madrid kadrosundan bir futbolcu", 'ligde en az 5 ya da ŞL\'de en az 3 maç'],
  'kd-ES1-2016': ["2016–17 sezonunda La Liga'yı ve Şampiyonlar Ligi'ni kazanan Real Madrid kadrosundan bir futbolcu", 'ligde en az 5 ya da ŞL\'de en az 3 maç'],
};
const PUAN = { 'kh-terim': { 'Göztepe': 84, 'Ankaragücü': 80 }, 'kr-burak': { Manisaspor: 78 }, 'kd-gs-2000': { 'Ahmet Yıldırım': 66 }, 'kd-tr-2002': { 'Nihat Kahveci': 34, 'Ümit Özat': 52 }, 'kd-ES1-2023': { 'Nico Paz': 78 }, 'kd-ES1-2014': { 'Marc-André ter Stegen': 40 } };
// Wikidata'nın yanlış yazdığı kulüp üyelikleri: Transfermarkt'ta oyuncunun o kulüple hiçbir bağı yok
const YANLIS = { realbarca: ['Javier Balboa'], 'eu-tk-114-631': ['Gökhan Töre'], 'eu-kk-27-583': ['Bixente Lizarazu'], 'eu-kk-506-46': ['Domenico Criscito'],
  'eu-kk-418-13': ['Pablo García'], 'eu-kk-13-5': ['Pablo García'], 'eu-kk-418-506': ['Mohamed Sissoko'], 'eu-kk-418-583': ['Mohamed Sissoko'], 'eu-kk-31-418': ['Mohamed Sissoko'], 'eu-kk-5-6195': ['Antonio Donnarumma'], 'eu-ku-31-spa': ['José Juan Figueras'] };
const ad = a => a.split('|')[0], ayni = (x, y) => { const s = new Set(y.split('|').map(norm)); return x.split('|').some(z => s.has(norm(z))); };
let sil = 0, ek = 0, cik = 0;
for (const [i, liste] of Object.entries(YANLIS)) for (const x of liste) {
  const p = G[i], j = p.a.findIndex(a => norm(ad(a)) === norm(x));
  if (j < 0) { if (G.hagi) console.log('bulunamadı', i, x); continue; }
  p.a.splice(j, 1); if (p.r) p.r.splice(j, 1); cik++;
}
for (const [s, k] of CIFT) {
  const A = G[s], K = G[k]; if (!A) continue;
  for (const x of A.a) {
    const j = K.a.findIndex(y => ayni(x, y));
    if (j >= 0) { const v = K.a[j].split('|'), g = new Set(v.map(norm)); for (const z of x.split('|')) if (!g.has(norm(z)) && !K.a.some((y, q) => q !== j && y.split('|').some(t => norm(t) === norm(z)))) { g.add(norm(z)); v.push(z); } K.a[j] = v.join('|'); continue; }
    const r = PUAN[k]?.[ad(x)]; if (r == null) throw new Error(`puan yok: ${k} · ${ad(x)}`);
    const q = K.r.findIndex(t => t > r), y = q < 0 ? K.a.length : q; K.a.splice(y, 0, x); K.r.splice(y, 0, r); ek++;
  }
  if (METIN[k]) [K.q, K.n] = METIN[k];
  B.splice(B.indexOf(A), 1); delete G[s]; sil++;
}
fs.writeFileSync(F, bankaYaz(html, B));
console.log(`${sil} tekrar silindi, ${ek} cevap eklendi, ${cik} yanlış cevap çıktı → ${B.length} soru`);

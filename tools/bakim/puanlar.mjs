// Puan düzeltmesi (Aralık 2026): 1000 sorunun bütün cevaplarının puanını Türkiye'deki futbolseverin bilinirliğine göre yazar.
//   node tools/bakim/puanlar.mjs [--yaz]      (iki kez çalıştırmak zararsız)
// Banka başka bir dalda değişince (cevap eklenince, silinince) yeniden çalıştırılır; en son çalışan betik bu olmalı.
//   puan-tablo.txt       soru kimliği → cevap=puan (soru bağlamında gözden geçirilmiş değerler)
//   puan-bilinirlik.txt  0–9 genel bilinirlik; tabloda olmayan yeni cevap, aynı sorudaki en yakın bilinirlikteki cevapların puanını alır
// Cevap listesi de bilinenden aza sıralanır (soru sonu listesi bu sırayı kullanıyor). Cevap silmez, eklemez.
import fs from 'fs';
import { bankaOku, bankaYaz } from '../bank/lib/banka.mjs';
const F = new URL('../../index.html', import.meta.url), oku = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8').split('\n').filter(l => l && l[0] !== '#');
const nrm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ı/g, 'i').replace(/ø/g, 'o').replace(/đ/g, 'd').replace(/ł/g, 'l');
const bol = l => { const i = l.indexOf(': '); return [l.slice(0, i), l.slice(i + 2)] };
const TABLO = {}, BIL = new Map();
for (const l of oku('puan-tablo.txt')) { const [id, v] = bol(l); TABLO[id] = new Map(v.split('|').map(x => { const i = x.lastIndexOf('='); return [nrm(x.slice(0, i)), +x.slice(i + 1)] })) }
for (const l of oku('puan-bilinirlik.txt')) { const [g, v] = bol(l); for (const n of v.split('|')) BIL.set(nrm(n), +g) }

const html = fs.readFileSync(F, 'utf8'), B = bankaOku(html), ort = a => Math.round(a.reduce((x, y) => x + y, 0) / a.length);
let degisen = 0, tahmin = [], yok = [];
for (const p of B) {
  const T = TABLO[p.id], ad = p.a.map(x => x.split('|')[0]);
  if (!T) { yok.push(p.id); continue }                                   // yeni soru: kendi puanı kalır
  const es = p.a.map((x, i) => T.get(nrm(ad[i])) ?? x.split('|').slice(1).map(t => T.get(nrm(t))).find(v => v !== undefined));  // ad değiştiyse takma addan bul
  const eskiR = p.r, r = es.map((v, i) => {
    if (v !== undefined) return v;
    tahmin.push(p.id + ' ' + ad[i]);
    const g = BIL.get(nrm(ad[i])), bilinen = ad.map((n, j) => [es[j], BIL.get(nrm(n))]).filter(([v, k]) => v !== undefined && k !== undefined);
    if (g !== undefined && bilinen.length) { const u = Math.min(...bilinen.map(([, k]) => Math.abs(k - g))); return ort(bilinen.filter(([, k]) => Math.abs(k - g) === u).map(([v]) => v)) }
    if (eskiR?.[i] > 0) return eskiR[i];
    const kom = [es.slice(0, i).reverse().find(v => v !== undefined), es.slice(i + 1).find(v => v !== undefined)].filter(v => v !== undefined);   // puansız: listedeki komşuları
    return kom.length ? ort(kom) : 50;
  });
  const sira = r.map((_, i) => i).sort((a, b) => r[a] - r[b] || a - b), a2 = sira.map(i => p.a[i]), r2 = sira.map(i => r[i]);
  if (JSON.stringify([a2, r2]) !== JSON.stringify([p.a, p.r])) { p.a = a2; p.r = r2; degisen++ }
}
fs.writeFileSync(F, bankaYaz(html, B));
console.log(B.length, 'soru ·', degisen, 'soru değişti ·', tahmin.length, 'cevap tabloda yok, bilinirlikten puanlandı ·', yok.length, 'soru tabloda yok, dokunulmadı', yok.join(' '));
if (process.argv.includes('--yaz')) console.log(tahmin.join('\n'));

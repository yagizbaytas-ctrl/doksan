#!/usr/bin/env node
// "Çok bilinenden az bilinene" sıralı ad listesini birlestir.mjs'in okuduğu aday JSON'una çevirir.
//   node sirali.mjs ../../sorular/sirali-1.txt [--baslangic=2026-12-23]   → out/elle-sirali-1.json
// Biçim:  ## id | soru | not | taban      (taban: ilk cevabın puanı; yazılmazsa 10, zor sorularda 25–45)
//         Ad, Ad|takma ad, Ad=puan, …     (virgülle; satırlar birleşir; puanı yazılan ad o puanı alır)
//         !Ad|takma ad                    (ünlem: bankadaki aynı adlı başka kişinin takma adları alınmaz)
// Takma adlar bankadaki ve sorular/binlik.txt'teki en geniş yazımdan tamamlanır; bankada hiç olmayan adlar ekrana yazılır.
import fs from 'node:fs';
import path from 'node:path';
import { zorluk } from './lib/score.mjs';
import { norm } from './lib/tr.mjs';

const KOK = path.join(import.meta.dirname, '../..');
const TAK = {}, TAM = {};   // TAM: aksanı da aynı yazılanlar (Eusébio ile Eusebio, Cafu ile Cafú ayrı kişi)
const tak = x => { const c = x.split('|')[0], k = norm(c); if (!TAK[k] || x.length > TAK[k].length) TAK[k] = x; if (!TAM[c] || x.length > TAM[c].length) TAM[c] = x; };
const html = fs.readFileSync(path.join(KOK, 'index.html'), 'utf8');
const B = JSON.parse(html.match(/<script id="bankData" type="application\/json">([\s\S]*?)<\/script>/)[1]);
for (const p of B) if (!/^sirali/.test(p.src || '')) p.a.forEach(tak);
const bin = path.join(KOK, 'sorular/binlik.txt');
if (fs.existsSync(bin)) for (const l of fs.readFileSync(bin, 'utf8').split('\n')) { const m = l.match(/^(?!#)(.+?)\s*=\s*\d+$/); if (m) tak(m[1]); }

const lev = (a, b) => { let p = [...Array(b.length + 1).keys()]; for (let i = 1; i <= a.length; i++) { const q = [i]; for (let j = 1; j <= b.length; j++) q[j] = Math.min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (a[i - 1] !== b[j - 1])); p = q; } return p[b.length]; };

const f = process.argv[2], out = [];
let cur = null;
for (let line of fs.readFileSync(f, 'utf8').split('\n')) {
  line = line.trim();
  if (!line || (line.startsWith('#') && !line.startsWith('##'))) continue;
  if (line.startsWith('##')) { const [id, q, n = '', t = ''] = line.slice(2).split('|').map(x => x.trim()); cur = { id, q, n, t: +t || 10, ham: [] }; out.push(cur); continue; }
  cur.ham.push(...line.split(',').map(x => x.trim()).filter(Boolean));
}
const yeni = {}, hata = [];
const qs = out.map(c => {
  const N = c.ham.length, H = Math.min(98, 60 + 1.3 * N), a = [], r = [], var_ = new Set();
  c.ham.forEach((x, i) => {
    const tek = x.startsWith('!'), m = x.match(/^(.+?)\s*=\s*(\d+)$/), ad = (m ? m[1] : x).replace(/^!/, '').split('|').map(s => s.trim()), k = norm(ad[0]), eski = TAM[ad[0]] || TAK[k];
    if (var_.has(k)) { hata.push(`${c.id}: "${ad[0]}" iki kez yazılmış`); return; }
    var_.add(k);
    let al = ad;
    if (tek) al = ad;
    else if (eski) { const g = new Set(), t = []; for (const s of [...eski.split('|'), ...ad.slice(1)]) if (!g.has(norm(s))) { g.add(norm(s)); t.push(s); } al = t; }
    else (yeni[ad[0]] ||= []).push(c.id);
    a.push(al); r.push(m ? +m[2] : Math.round(c.t + (H - c.t) * (N > 1 ? i / (N - 1) : 0) ** 0.8));
  });
  // aynı takma ad iki cevapta geçiyorsa daha çok bilinende kalır (yalnız soyadı gibi kısa adlar için)
  const sahip = {}; a.forEach((al, i) => al.forEach((s, j) => { const k = norm(s); if (j === 0) sahip[k] = i; }));
  a.forEach((al, i) => al.forEach(s => { const k = norm(s); if (!(k in sahip) || (r[i] < r[sahip[k]] && norm(a[sahip[k]][0]) !== k)) sahip[k] = i; }));
  const A = a.map((al, i) => al.filter((s, j) => j === 0 || sahip[norm(s)] === i).join('|'));
  const s = A.map((x, i) => [x, r[i]]).sort((x, y) => x[1] - y[1]);
  if (s.length < 3) hata.push(`${c.id}: en az 3 cevap gerekir`);
  return { onay: true, sil: [], id: c.id, q: c.q, n: c.n, a: s.map(x => x[0]), r: s.map(x => x[1]), _meta: { tpl: 'elle', uyarilar: [] }, d: zorluk(s.map(x => x[1])) };
});
const ids = qs.map(q => q.id); for (const i of ids) if (ids.indexOf(i) !== ids.lastIndexOf(i)) hata.push(`${i}: aynı id iki kez`);
if (hata.length) { console.error(hata.join('\n')); process.exit(1); }
const t = process.argv.find(x => x.startsWith('--baslangic='))?.split('=')[1];
if (t) { if (!/^\d{4}-\d\d-\d\d$/.test(t)) throw new Error('--baslangic YYYY-AA-GG olmalı'); for (const q of qs) q.t = t; }
if (process.argv.includes('--yeni')) {
  const K = Object.keys(TAK);
  for (const [ad, y] of Object.entries(yeni)) {
    const k = norm(ad), son = k.split(' ').at(-1);
    const yak = K.filter(x => Math.abs(x.length - k.length) < 3 && lev(x, k) <= (k.length > 8 ? 2 : 1)).slice(0, 3);
    const soy = yak.length ? [] : K.filter(x => x.split(' ').at(-1) === son && x[0] === k[0]).slice(0, 3);
    console.log(`  ${ad}${yak.length ? ' ≈ ' + yak.map(x => TAK[x].split('|')[0]).join(' / ') : soy.length ? ' ~ ' + soy.map(x => TAK[x].split('|')[0]).join(' / ') : ''}  [${[...new Set(y)].join(' ')}]`);
  }
}
const o = path.join(import.meta.dirname, 'out', `elle-${path.basename(f, '.txt')}.json`);
fs.mkdirSync(path.dirname(o), { recursive: true }); fs.writeFileSync(o, JSON.stringify(qs, null, 1));
console.log(`${qs.length} soru (${qs.filter(q => q.d === 'N').length} Normal, ${qs.filter(q => q.d === 'X').length} Niş) · ${qs.reduce((s, q) => s + q.a.length, 0)} cevap · bankada olmayan ad: ${Object.keys(yeni).length} → ${path.relative(process.cwd(), o)}`);

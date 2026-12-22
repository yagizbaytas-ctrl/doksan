#!/usr/bin/env node
// Puanlama (index.html → scoreOf): her soruda en az 5 cevap, 5 kademenin hepsi ve 100 puanlık bir cevap var; daha az bilinen cevap daha az puan vermiyor.
//   node tools/bank/test/puan.mjs
import fs from 'node:fs';
import { bankaOku } from '../lib/banka.mjs';

const html = fs.readFileSync(new URL('../../../index.html', import.meta.url), 'utf8');
const BANK = bankaOku(html);
const scoreOf = new Function(html.slice(html.indexOf('const TIERS='), html.indexOf('const UNIQ=')) + ';return scoreOf')();

const hata = [], kademe = {};
for (const q of BANK) {
  const p = q.a.map((_, i) => scoreOf(q, i)), pts = p.map(x => x.pts);
  if (Math.max(...pts) !== 100) hata.push(`${q.id}: en yüksek puan ${Math.max(...pts)}`);
  if (q.a.length < 5) hata.push(`${q.id}: ${q.a.length} cevap`);
  if (new Set(p.map(x => x.tier.name)).size < 5) hata.push(`${q.id}: boş kademe var`);
  if (pts.some(x => !(x >= 1 && x <= 100))) hata.push(`${q.id}: 1-100 dışında puan`);
  if (q.r) for (let i = 0; i < pts.length; i++) {
    for (let j = 0; j < i; j++) if ((q.r[i] - q.r[j]) * (pts[i] - pts[j]) < 0) hata.push(`${q.id}: sıra bozuk`);
  }
  for (const x of p) kademe[x.tier.name] = (kademe[x.tier.name] || 0) + 1;
}
for (const h of hata.slice(0, 10)) console.log('✗', h);
console.log(hata.length ? `${hata.length} hata` : `${BANK.length} sorunun hepsinde 5 kademe ve 100 puanlık cevap var ·`, hata.length ? '' : kademe);
process.exit(hata.length ? 1 : 0);

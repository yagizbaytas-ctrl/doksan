#!/usr/bin/env node
// Günlük 7 soruyu (index.html → dailySet) bir yıl ileri sarar: her gün 7 farklı soru, aynı soru en az 100 gün arayla.
//   node tools/bank/test/gunluk.mjs
import fs from 'node:fs';
import { bankaOku } from '../lib/banka.mjs';

const html = fs.readFileSync(new URL('../../../index.html', import.meta.url), 'utf8');
const BANK = bankaOku(html), al = re => html.match(re)[0];
const kod = [al(/const NICHE=new Set\(\[[^\]]*\]\);?/), al(/^const isNiche=.*$/m), html.slice(html.indexOf('const dayNo='), html.indexOf('function dailyRecs'))].join('\n');
const { dailySet, gunAdi, isNiche } = new Function('BANK', `const BY=Object.fromEntries(BANK.map(p=>[p.id,p]));${kod};return{dailySet,gunAdi,isNiche}`)(BANK);

const son = new Map(), hata = []; let enAz = Infinity;
for (let g = 6; g <= 371; g++) {
  const gun = gunAdi(g), s = dailySet(gun);
  if (new Set(s).size !== 7) hata.push(`${gun}: ${s.length} soru`);
  for (const id of s) {
    const q = BANK.find(p => p.id === id);
    if (isNiche(id) || q.t > gun) hata.push(`${gun}: ${id} bu gün çıkmamalı`);
    if (son.has(id)) enAz = Math.min(enAz, g - son.get(id));
    son.set(id, g);
  }
}
if (enAz < 100) hata.push(`aynı soru ${enAz} gün sonra tekrar gelmiş`);
for (const h of hata.slice(0, 10)) console.log('✗', h);
console.log(hata.length ? `${hata.length} hata` : `1 yıl denendi: her gün 7 farklı soru, en kısa tekrar aralığı ${enAz} gün`);
process.exit(hata.length ? 1 : 0);

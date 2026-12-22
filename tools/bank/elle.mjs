#!/usr/bin/env node
// Elle yazılmış soru dosyasını (sorular/*.txt) birlestir.mjs'in okuduğu aday JSON'una çevirir.
//   node elle.mjs ../../sorular/yaratici-1.txt   → out/elle-yaratici-1.json
//   … --baslangic=2026-12-23   → sorular günlük sete bu tarihten önce girmez (o günün seti ortasında değişmesin)
import fs from 'node:fs';
import path from 'node:path';
import { zorluk } from './lib/score.mjs';
import { norm } from './lib/tr.mjs';

export function oku(text) {
  const out = []; let cur = null;
  text.split('\n').forEach((line, ln) => {
    line = line.trim();
    if (!line || (line.startsWith('#') && !line.startsWith('##'))) return;
    if (line.startsWith('##')) {
      const [id, q, n = ''] = line.slice(2).split('|').map(x => x.trim());
      cur = { onay: true, sil: [], id, q, n, a: [], r: [], _meta: { tpl: 'elle', uyarilar: [] } }; out.push(cur); return;
    }
    const m = line.match(/^(.+?)\s*=\s*(\d+)$/);
    if (!m || !cur) throw new Error(`${ln + 1}. satır okunamadı: ${line}`);
    const r = +m[2]; if (r < 1 || r > 100) throw new Error(`${ln + 1}. satır: puan 1–100 olmalı`);
    cur.a.push(m[1].split('|').map(x => x.trim()).join('|')); cur.r.push(r);
  });
  for (const q of out) {
    const ord = q.a.map((a, i) => [a, q.r[i]]).sort((x, y) => x[1] - y[1]);   // az bilinene doğru
    q.a = ord.map(x => x[0]); q.r = ord.map(x => x[1]); q.d = zorluk(q.r);
    const ad = q.a.map(a => norm(a.split('|')[0]));
    if (new Set(ad).size !== ad.length) throw new Error(`${q.id}: aynı cevap iki kez yazılmış`);
    if (q.a.length < 3) throw new Error(`${q.id}: en az 3 cevap gerekir`);
  }
  const ids = out.map(q => q.id); if (new Set(ids).size !== ids.length) throw new Error('aynı id iki kez kullanılmış');
  return out;
}

if (process.argv[1] === import.meta.filename) {
  const f = process.argv[2];
  const qs = oku(fs.readFileSync(f, 'utf8'));
  const t = process.argv.find(x => x.startsWith('--baslangic='))?.split('=')[1];
  if (t) { if (!/^\d{4}-\d\d-\d\d$/.test(t)) throw new Error('--baslangic YYYY-AA-GG olmalı'); for (const q of qs) q.t = t; }
  const dir = path.join(import.meta.dirname, 'out'); fs.mkdirSync(dir, { recursive: true });
  const o = path.join(dir, `elle-${path.basename(f, '.txt')}.json`);
  fs.writeFileSync(o, JSON.stringify(qs, null, 1));
  console.log(`${qs.length} soru (${qs.filter(q => q.d === 'N').length} Normal, ${qs.filter(q => q.d === 'X').length} Niş) → ${path.relative(process.cwd(), o)}`);
}

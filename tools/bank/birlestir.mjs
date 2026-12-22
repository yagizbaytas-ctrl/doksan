#!/usr/bin/env node
// Onaylanan aday soruları oyunun bankasına ekler.
//   node birlestir.mjs out/aday-2026-12-18.json            → ../../index.html'e yazar
//   node birlestir.mjs out/aday-….json --kuru               → yalnızca ne olacağını gösterir
//   node birlestir.mjs out/aday-….json --degistirme         → mevcut soruların yerine geçme, yalnızca yenileri ekle
import fs from 'node:fs';
import path from 'node:path';
import { bankaOku, bankaYaz } from './lib/banka.mjs';
import { norm } from './lib/tr.mjs';

export function birlestir(bank, adaylar, { degistirme = false } = {}) {
  const byId = new Map(bank.map((b, i) => [b.id, i]));
  const rapor = { eklendi: [], yenilendi: [], atlandi: [], eskidenKalan: [] };
  for (const c of adaylar) {
    if (c.onay === false) { rapor.atlandi.push(`${c.id} (onay: false)`); continue; }
    // "sil" listesindeki cevapları (ad ya da takma ad) çıkar
    const sil = new Set((c.sil || []).map(norm));
    const keep = c.a.map((a, i) => [a, c.r[i]]).filter(([a]) => !a.split('|').some(x => sil.has(norm(x))));
    if (keep.length < 3) { rapor.atlandi.push(`${c.id} (3'ten az cevap kaldı)`); continue; }
    const row = { id: c.id, q: c.q, n: c.n, a: keep.map(x => x[0]), r: keep.map(x => x[1]), d: c.d };
    if (c.t && !byId.has(c.id)) row.t = c.t;   // günlük sete giriş tarihi (yalnızca yeni sorular)
    const hedef = c._meta?.mevcut ?? (byId.has(c.id) ? c.id : null);
    if (hedef && byId.has(hedef)) {
      if (degistirme) { rapor.atlandi.push(`${c.id} (mevcut "${hedef}" ile aynı, --degistirme)`); continue; }
      const old = bank[byId.get(hedef)];
      // Eski takma adları koru; Wikidata'da olmayan eski cevapları da kaybetme
      const yeni = new Map(row.a.map((a, i) => [norm(a.split('|')[0]), i]));
      for (const oa of old.a) {
        const parts = oa.split('|'), i = parts.map(norm).map(k => yeni.get(k)).find(x => x !== undefined);
        if (i !== undefined) {
          const have = new Set(row.a[i].split('|').map(norm));
          row.a[i] = [row.a[i], ...parts.filter(p => !have.has(norm(p)))].join('|');
        } else {
          row.a.push(oa); row.r.push(50);   // bilinirliği bilinmiyor: orta kademe (FÜZE)
          rapor.eskidenKalan.push(`${hedef}: ${parts[0]}`);
        }
      }
      // oyun listeyi "az bilinene doğru" gösteriyor: puana göre yeniden sırala
      const ord = row.a.map((a, i) => [a, row.r[i]]).sort((x, y) => x[1] - y[1]);
      row.a = ord.map(x => x[0]); row.r = ord.map(x => x[1]);
      row.id = hedef; if (old.t) row.t = old.t;
      bank[byId.get(hedef)] = row;
      rapor.yenilendi.push(`${hedef} ← ${c.id} (${old.a.length} → ${row.a.length} cevap)`);
    } else {
      byId.set(row.id, bank.length);
      bank.push(row);
      rapor.eklendi.push(row.id);
    }
  }
  return rapor;
}

async function main() {
  const file = process.argv[2];
  if (!file) { console.error('Kullanım: node birlestir.mjs out/aday-….json [--kuru] [--degistirme] [--html=../../index.html]'); process.exit(1); }
  const a = k => process.argv.find(x => x.startsWith('--' + k));
  const html = path.resolve(import.meta.dirname, a('html')?.split('=')[1] || '../../index.html');
  const src = fs.readFileSync(html, 'utf8');
  const bank = bankaOku(src), once = bank.length;
  const r = birlestir(bank, JSON.parse(fs.readFileSync(file, 'utf8')), { degistirme: !!a('degistirme') });
  console.log(`Eklendi: ${r.eklendi.length} · Yenilendi: ${r.yenilendi.length} · Atlandı: ${r.atlandi.length}`);
  for (const x of r.yenilendi) console.log('  ♻️ ', x);
  for (const x of r.atlandi) console.log('  ⏭  ', x);
  if (r.eskidenKalan.length) console.log(`  Wikidata'da bulunmayan ${r.eskidenKalan.length} eski cevap korundu (puan 50):\n    ` + r.eskidenKalan.join('\n    '));
  console.log(`Banka: ${once} → ${bank.length} soru`);
  if (a('kuru')) { console.log('(--kuru: dosyaya yazılmadı)'); return; }
  fs.writeFileSync(html, bankaYaz(src, bank));
  console.log(`Yazıldı: ${path.relative(process.cwd(), html)}  (${(fs.statSync(html).size / 1024).toFixed(0)} KB)`);
}
if (process.argv[1] === import.meta.filename) main();

#!/usr/bin/env node
// Seri (yedek oyuncu) ve meydan okuma bağlantısı (index.html → seriBilgi, meydanKodu, meydanCoz) gerçek bankayla.
//   node tools/bank/test/ozellik.mjs
import fs from 'node:fs';
import assert from 'node:assert/strict';
import { bankaOku } from '../lib/banka.mjs';

const html = fs.readFileSync(new URL('../../../index.html', import.meta.url), 'utf8');
const BANK = bankaOku(html);
const al = (a, b) => { const i = html.indexOf(a), j = html.indexOf(b, i); assert(i >= 0 && j > i, a); return html.slice(i, j); };
const kod = [
  al('const XMAP=', '// ================= PUANLAMA'),
  al('const TIERS=', 'const UNIQ='),
  al('const dayNo=', '// Günlük 7 soru'),
  al('const gunAdi=', 'const karma='),
  al('function seriBilgi(', 'function streak('),
  al('const b64=', 'const adres='),
  al('const kisa=(x,n)', 'const kareler='),
].join('\n');
const o = new Function('BANK', 'BY', 'dailyRecs', 'today', 'LS', 'OZELLIK',
  kod + ';return{seriBilgi,dayNo,soruOzet,ozet,canon,scoreOf,meydanKodu,meydanCoz,adBul}')(
  BANK, Object.fromEntries(BANK.map(q => [q.id, q])), () => ({}), () => '2027-01-14', { get: (k, v) => v }, { yedek: true });

// Ocak 2027'de oynanan günler → seri
for (const [bugun, gunler, beklenen] of [
  [12, [8, 9, 10, 11, 12], 5], [12, [8, 9, 10, 12], 4], [12, [8, 9, 10], 3], [12, [8, 9, 12], 1], [12, [8, 9], 0], [12, [], 0],
  [14, [4, 5, 7, 8, 9, 10, 11, 12, 14], 9], // kaçan iki gün arasında 7 gün var: ikisi de kapanır
  [14, [5, 6, 8, 9, 10, 11, 12, 14], 6], // 6 gün var: eskisi kapanmaz
]) {
  const ad = g => `2027-01-${String(g).padStart(2, '0')}`;
  assert.equal(o.seriBilgi(Object.fromEntries(gunler.map(g => [ad(g), {}])), o.dayNo(ad(bugun))).s, beklenen, `${bugun}: ${gunler}`);
}

// bağlantı: bütün sorular 7'şerli yazılıp geri okunur, her cevap doğru adla gelmeli
assert.equal(new Set(BANK.map(q => o.soruOzet(q.id))).size, BANK.length, 'iki sorunun özeti aynı');
let cevap = 0, karisan = 0;
for (let i = 0; i < BANK.length; i++) {
  const l = Array.from({ length: 7 }, (_, j) => BANK[(i + j) % BANK.length]);
  const hist = l.map((q, j) => { const n = (i * 7 + j * 3) % q.a.length, p = o.scoreOf(q, n); return j === 4 ? { ok: false, id: q.id } : { ok: true, id: q.id, ad: o.canon(q.a[n]), k: p.tier.k, pts: p.pts, s: false }; });
  hist[1].pts *= 2; hist[1].s = true;
  const m = o.meydanCoz(o.meydanKodu({ hist }, 9, 'Çağrı Ş.'));
  assert(m && m.ad === 'Çağrı Ş.' && m.gun === 9);
  assert.deepEqual(m.q, l.map(q => q.id));
  m.cev.forEach((c, j) => { assert.equal(c.ok, hist[j].ok); if (c.ok) { assert.equal(c.pts, hist[j].pts); assert.equal(c.k, hist[j].k); assert.equal(c.s, hist[j].s); } });
}
for (const q of BANK) { const g = new Set(); for (const a of q.a) { const x = o.ozet(a); cevap++; if (g.has(x)) karisan++; g.add(x); } }
assert(karisan / cevap < 0.001, `aynı özetli cevap çok: ${karisan}`);
for (const k of ['', '1', '1.9.aaaaa.0.YQ', '2.9.x.0.a', '1.0.' + 'a'.repeat(35) + '.0_0_0_0_0_0_0.YQ']) assert.equal(o.meydanCoz(k), null, k);
console.log(`Seri 8 durumda doğru; ${BANK.length} sorunun bağlantısı geri okundu, ${cevap} cevaptan ${karisan} tanesinin özeti sorusundaki başka bir cevapla aynı`);

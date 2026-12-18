// Ağsız test: node test/test.mjs
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import * as P from '../params.mjs';
import { build, kisaKulupAdi, isClub } from '../lib/build.mjs';
import { scoreQuestion, rOf, zorluk, dagilim } from '../lib/score.mjs';
import { tr, norm } from '../lib/tr.mjs';
import { bankaOku, bankaYaz } from '../lib/banka.mjs';
import { birlestir } from '../birlestir.mjs';

let n = 0; const t = (ad, fn) => { fn(); n++; console.log('✓', ad); };

t('Türkçe ekler', () => {
  assert.equal(tr.ilgi('Lionel Messi'), "Lionel Messi'nin");
  assert.equal(tr.ilgi('Arda Turan'), "Arda Turan'ın");
  assert.equal(tr.ilgi('Fatih Terim'), "Fatih Terim'in");
  assert.equal(tr.ilgi('Gheorghe Hagi'), "Gheorghe Hagi'nin");
  assert.equal(tr.bulunma('Beşiktaş'), "Beşiktaş'ta");
  assert.equal(tr.bulunma('Galatasaray'), "Galatasaray'da");
  assert.equal(tr.belirtme('Fenerbahçe'), "Fenerbahçe'yi");
  assert.equal(tr.belirtme('Trabzonspor'), "Trabzonspor'u");
});

t('Kulüp adı kısaltma ve alt takım filtresi', () => {
  assert.equal(kisaKulupAdi('Manchester United F.C.'), 'Manchester United');
  assert.equal(kisaKulupAdi('AC Milan'), 'Milan');
  assert.equal(kisaKulupAdi('Galatasaray S.K.'), 'Galatasaray');
  assert.equal(kisaKulupAdi('PSV Eindhoven'), 'PSV Eindhoven');
  assert.equal(kisaKulupAdi('1. FC Köln'), 'Köln');
  assert.ok(isClub({ enL: 'FC Porto', types: ['Q476028'] }));
  assert.ok(isClub({ enL: 'Chelsea F.C.', types: ['Q476028'] }));
  assert.ok(isClub({ enL: 'Galatasaray S.K.', types: ['Q476028'] }));
  assert.ok(!isClub({ enL: 'FC Porto B', types: ['Q476028'] }));
  assert.ok(!isClub({ enL: 'Real Madrid Castilla', types: ['Q476028'] }));
  assert.ok(!isClub({ enL: 'Brazil national football team', types: ['Q476028', 'Q6979593'] }));
});

t('Puan eğrisi: log ölçek, 10..100, liste uzunluğundan bağımsız', () => {
  assert.deepEqual(rOf([50, 50]), [10, 10]);                    // %50 pay → 10
  const r = rOf([900, 90, 9, 1]);                               // %90, %9, %0.9, %0.1
  assert.deepEqual(r, [10, 35, 68, 100]);
  // 3 cevaplı soruda da nadir cevap DOKSAN olabilir (eski formülde imkânsızdı)
  assert.ok(rOf([1000, 500, 1])[2] >= 85);
  assert.equal(zorluk(Array(20).fill(30)), 'N');
  assert.equal(zorluk(Array(10).fill(30)), 'N');                 // kısa ama bilinir
  assert.equal(zorluk([10, 60, 70, 90, 100]), 'X');              // tek bilinen cevap
});

// ---- Yapay "ham" veri: Wikidata'dan gelecek yapıyla aynı
const E = {}; let id = 100;
const kisi = (ad, o = {}) => { const q = 'Q' + id++; E[q] = { enL: ad, trL: ad, sl: 20, trT: ad, enT: ad, alts: [], ns: [], cit: [], types: ['Q5'], pos: [], occ: ['Q937857'], pvTr: 1000, pvEn: 1000, ...o }; return q; };
const kulup = (ad, o = {}) => { const q = 'Q' + id++; E[q] = { enL: ad, trL: ad, sl: 50, trT: ad, enT: ad, alts: [], types: ['Q476028'], ...o }; return q; };
const BRA = 'Q155', TUR = 'Q43';
const br = [
  kisi('Felipe Melo', { ns: [BRA], pvTr: 90000, pvEn: 40000, sl: 30 }),
  kisi('Cláudio Taffarel', { ns: [BRA], pvTr: 40000, pvEn: 30000, sl: 40, pos: ['Q201330'] }),
  kisi('Mário Jardel', { ns: [BRA], pvTr: 30000, pvEn: 20000, alts: ['Jardel', 'Super Mario'] }),
  kisi('Alex Telles', { ns: [BRA], pvTr: 20000, pvEn: 60000 }),
  kisi('Elano', { ns: [BRA], pvTr: 5000, pvEn: 8000 }),
  kisi('Capone', { ns: [BRA], pvTr: 300, pvEn: 100, sl: 3 }),
  kisi('Marcão', { ns: [BRA], pvTr: 200, pvEn: 50, sl: 2 }),
  kisi('Fernando', { cit: [BRA], pvTr: 800, pvEn: 900 }),     // P1532 yok → P27'ye düşer
  kisi('Fernando', { ns: [BRA], pvTr: 10, pvEn: 10, sl: 1 }),  // aynı isim: birleşmeli
  kisi('Лукас', { ns: [BRA] }),                                // Latin değil: elenmeli
];
const tr1 = [kisi('Hakan Şükür', { ns: [TUR], pvTr: 200000, pvEn: 50000, pos: [] }), kisi('Volkan Demirel', { ns: [TUR], pos: ['Q201330'] }), kisi('Rüştü Reçber', { ns: [TUR], pos: ['Q201330'] })];
const gs = [...br, ...tr1.slice(0, 1)], fb = [br[1], br[3], br[4], br[5], tr1[0], tr1[1], tr1[2]];
const c1 = kulup('FC Porto', { alts: ['Porto'] }), c2 = kulup('Inter Milan', { trL: 'Inter', alts: ['Internazionale'] }), c3 = kulup('Real Madrid CF'), c4 = kulup('Chelsea F.C.'), c5 = kulup('Real Madrid Castilla');
const mou = kisi('José Mourinho', { occ: ['Q628099'] });
const HAM = {
  cozum: { kulup: { gs: 'QGS', fb: 'QFB' }, ulke: { bra: BRA, tur: TUR }, odul: {} },
  kadro: { gs, fb }, hoca: { gs: [mou, kisi('Fatih Terim'), kisi('Jupp Derwall'), kisi('Mircea Lucescu')] },
  kisi: { [mou]: { calistirdigi: [c1, c2, c3, c4, c5] } }, odul: {}, ent: E,
};

let cands, final;
t('Şablonlardan soru üretimi', () => {
  cands = build(HAM, P, { not: 'Wikidata, test' });
  const ids = cands.map(c => c.id).sort();
  assert.deepEqual(ids, ['hk-jose-mourinho', 'kg-fb', 'kh-gs', 'kk-gs-fb', 'ku-fb-bra', 'ku-fb-tur', 'ku-gs-bra'].sort());
  const gsbr = cands.find(c => c.id === 'ku-gs-bra');
  assert.equal(gsbr.q, "Galatasaray'da forma giymiş bir Brezilyalı futbolcu");
  assert.equal(gsbr.a.length, 9);                                 // Kiril isim elendi
  assert.deepEqual(gsbr.a.find(a => a.ad === 'Mário Jardel').alts, ['Jardel', 'Super Mario']);
  const hk = cands.find(c => c.id === 'hk-jose-mourinho');
  assert.equal(hk.q, "José Mourinho'nun çalıştırdığı bir kulüp");
  assert.deepEqual(hk.a.map(a => a.ad), ['Porto', 'Inter', 'Real Madrid', 'Chelsea']);   // Castilla elendi, adlar kısaldı
  assert.ok(hk.a.find(a => a.ad === 'Inter').alts.includes('Internazionale'));
});

t('Puanlama: bilinirliğe göre sıralama, aynı isim birleşir', () => {
  final = cands.map(c => scoreQuestion(c, q => E[q]));
  const g = final.find(q => q.id === 'ku-gs-bra');
  assert.equal(g.a.length, 8);                                     // iki Fernando tek cevap
  assert.equal(g.a[0].split('|')[0], 'Felipe Melo');
  assert.equal(g.a.at(-1).split('|')[0], 'Marcão');
  assert.ok(g.r[0] < 25 && g.r.at(-1) >= 85, JSON.stringify(g.r)); // bariz düşük, nadir DOKSAN
  assert.ok(g.r.every((x, i) => i === 0 || x >= g.r[i - 1]));
  assert.ok(g._meta.uyarilar.some(u => u.includes('birleştirildi')));
  const d = dagilim(final);
  assert.equal(Object.values(d.uniform).reduce((a, b) => a + b, 0) >= 98, true);
});

t('Bankaya birleştirme: yeni ekle, mevcut soruyu yenile, eski cevap/takma adı koru, sil listesi', () => {
  const html = fs.readFileSync(path.resolve(import.meta.dirname, '../../../index.html'), 'utf8');
  const bank = bankaOku(html), once = bank.length;
  const eskiGsbr = bank.find(b => b.id === 'gsbr');
  const adaylar = final.map(q => ({ onay: true, sil: [], ...q }));
  adaylar.find(q => q.id === 'ku-gs-bra')._meta.mevcut = 'gsbr';
  adaylar.find(q => q.id === 'kg-fb').sil = ['Volkan Demirel', 'Rüştü Reçber'];   // 3'ten az kalır → atlanır
  adaylar.find(q => q.id === 'kk-gs-fb').onay = false;
  const r = birlestir(bank, adaylar);
  assert.deepEqual(r.yenilendi.length, 1);
  assert.ok(r.atlandi.some(x => x.startsWith('kg-fb')) && r.atlandi.some(x => x.startsWith('kk-gs-fb')));
  const g = bank.find(b => b.id === 'gsbr');
  assert.equal(g.a.length, g.r.length);
  assert.ok(g.r.every((x, i) => i === 0 || x >= g.r[i - 1]), 'puana göre sıralı');
  for (const oa of eskiGsbr.a) assert.ok(g.a.some(a => a.split('|').map(norm).includes(norm(oa.split('|')[0]))), oa);
  assert.ok(g.a.some(a => a.startsWith('Lincoln')) && g.r[g.a.findIndex(a => a.startsWith('Lincoln'))] === 50);
  assert.equal(bank.length, once + r.eklendi.length);
  const out = bankaYaz(html, bank);
  assert.equal(bankaOku(out).length, bank.length);
  fs.mkdirSync(path.resolve(import.meta.dirname, '../out'), { recursive: true });
  fs.writeFileSync(path.resolve(import.meta.dirname, '../out/test-index.html'), out);
});

console.log(`\n${n} test geçti`);

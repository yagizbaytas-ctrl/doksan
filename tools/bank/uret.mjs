#!/usr/bin/env node
// Doksan soru bankası üretici.
//   node uret.mjs                 → Wikidata + görüntüleme verisiyle aday soruları üretir
//   node uret.mjs --pv-yok        → görüntüleme yerine yalnızca dil sayısı (sitelinks) kullanır (daha hızlı, kaba)
//   node uret.mjs --sadece=ku,kk  → yalnızca belirtilen şablonlar
//   node uret.mjs --K=30          → puan eğrisinin eğimi (varsayılan 33.3)
// Çıktı: out/aday-YYYY-MM-DD.json (birlestir.mjs'e verilir) ve out/aday-YYYY-MM-DD.md (inceleme raporu)
import fs from 'node:fs';
import path from 'node:path';
import * as P from './params.mjs';
import { sparql, qid, search, pageviews, flushPV, pool } from './lib/wd.mjs';
import { build, unluler } from './lib/build.mjs';
import { scoreQuestion, dagilim, tierOf, HEDEF } from './lib/score.mjs';
import { bankaOku, soruAnahtari } from './lib/banka.mjs';

const DIR = import.meta.dirname;
const arg = (k, d) => { const a = process.argv.find(x => x.startsWith(`--${k}`)); return a ? (a.includes('=') ? a.split('=')[1] : true) : d; };
const MODE = arg('pv-yok') ? 'sl' : 'pv', K = +arg('K', 33.3), SADECE = arg('sadece') ? String(arg('sadece')).split(',') : null;
const HTML = path.resolve(DIR, arg('html', '../../index.html'));
const vals = qs => qs.map(q => 'wd:' + q).join(' ');
const chunk = (a, n) => Array.from({ length: Math.ceil(a.length / n) }, (_, i) => a.slice(i * n, i * n + n));
const log = (...a) => console.error(...a);

// ---------- 1) Parametreleri Wikidata öğelerine çöz ----------
const TIP = {
  kulup: ['Q476028'],
  ulke: ['Q6256', 'Q3624078', 'Q3336843', 'Q7275'],
  odul: null,
};
async function coz(items, tip, enBuyuk) {
  const res = {}, uyar = [];
  for (const it of items) {
    if (it.q) { res[it.key] = it.q; continue; }
    const ids = await search(it.ara, 'en');
    if (!ids.length) { uyar.push(`bulunamadı: ${it.ara}`); continue; }
    if (!TIP[tip]) { res[it.key] = ids[0]; continue; }
    const rows = await sparql(`SELECT ?x ?t ?sl WHERE { VALUES ?x { ${vals(ids)} } ?x wikibase:sitelinks ?sl . OPTIONAL { ?x wdt:P31 ?t } }`, `çöz: ${it.ara}`);
    const info = new Map();
    for (const r of rows) { const x = qid(r.x); const o = info.get(x) || { sl: +r.sl, t: new Set() }; if (r.t) o.t.add(qid(r.t)); info.set(x, o); }
    let ok = ids.filter(x => info.get(x) && TIP[tip].some(t => info.get(x).t.has(t)));
    if (enBuyuk) ok.sort((a, b) => info.get(b).sl - info.get(a).sl);
    if (!ok.length) { ok = ids; uyar.push(`tip doğrulanamadı, ilk sonuç alındı: ${it.ara} → ${ids[0]}`); }
    res[it.key] = ok[0];
  }
  return { res, uyar };
}

// ---------- 2) Varlık bilgisi (etiket, makale, dil sayısı, uyruk, mevki…) ----------
async function meta(qs, ent) {
  const need = [...new Set(qs)].filter(q => !ent[q]);
  for (const [bi, b] of chunk(need, 60).entries()) {
    const rows = await sparql(`
SELECT ?x ?sl ?trL ?enL ?trT ?enT
  (GROUP_CONCAT(DISTINCT ?alt; separator="||") AS ?alts) (GROUP_CONCAT(DISTINCT ?ns; separator=" ") AS ?nsS)
  (GROUP_CONCAT(DISTINCT ?cz; separator=" ") AS ?czS) (GROUP_CONCAT(DISTINCT ?t; separator=" ") AS ?tS)
  (GROUP_CONCAT(DISTINCT ?pos; separator=" ") AS ?posS) (GROUP_CONCAT(DISTINCT ?oc; separator=" ") AS ?ocS)
WHERE {
  VALUES ?x { ${vals(b)} }
  OPTIONAL { ?x wikibase:sitelinks ?sl }
  OPTIONAL { ?x rdfs:label ?trL FILTER(LANG(?trL) = "tr") }
  OPTIONAL { ?x rdfs:label ?enL FILTER(LANG(?enL) = "en") }
  OPTIONAL { ?trA schema:about ?x ; schema:isPartOf <https://tr.wikipedia.org/> ; schema:name ?trT }
  OPTIONAL { ?enA schema:about ?x ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?enT }
  OPTIONAL { ?x skos:altLabel ?alt FILTER(LANG(?alt) = "tr" || LANG(?alt) = "en") }
  OPTIONAL { ?x wdt:P1532 ?ns } OPTIONAL { ?x wdt:P27 ?cz } OPTIONAL { ?x wdt:P31 ?t }
  OPTIONAL { ?x wdt:P413 ?pos } OPTIONAL { ?x wdt:P106 ?oc }
} GROUP BY ?x ?sl ?trL ?enL ?trT ?enT`, `varlık bilgisi ${bi + 1}/${Math.ceil(need.length / 60)}`);
    const sp = s => (s ? s.split(' ').filter(Boolean).map(qid) : []);
    for (const r of rows) {
      const x = qid(r.x);
      if (ent[x]) continue;   // aynı öğe için birden çok etiket satırı gelirse ilki yeter
      ent[x] = { trL: r.trL, enL: r.enL, trT: r.trT, enT: r.enT, sl: +r.sl || 0, alts: r.alts ? r.alts.split('||') : [],
        ns: sp(r.nsS), cit: sp(r.czS), types: sp(r.tS), pos: sp(r.posS), occ: sp(r.ocS) };
    }
  }
}

async function hamVeri() {
  const f = path.join(DIR, 'cache', 'ham.json');
  const H = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : { ent: {} };
  const save = () => fs.writeFileSync(f, JSON.stringify(H));
  log('1/5 Parametreler çözülüyor…');
  const a = await coz(P.KULUPLER, 'kulup', true), b = await coz(P.ULKELER, 'ulke', false), c = await coz(P.ODULLER, 'odul', false);
  H.cozum = { kulup: a.res, ulke: b.res, odul: c.res };
  H.cozumUyari = [...a.uyar, ...b.uyar, ...c.uyar];

  log('2/5 Kadrolar ve teknik direktörler…');
  H.kadro = {}; H.hoca = {};
  for (const k of P.KULUPLER) {
    const q = H.cozum.kulup[k.key]; if (!q) continue;
    H.kadro[k.key] = (await sparql(`SELECT DISTINCT ?x WHERE { ?x wdt:P54 wd:${q} ; wdt:P106 wd:Q937857 . }`, `kadro: ${k.ad}`)).map(r => qid(r.x));
    H.hoca[k.key] = (await sparql(`SELECT DISTINCT ?x WHERE { { wd:${q} p:P286/ps:P286 ?x } UNION { ?x wdt:P6087 wd:${q} } }`, `hocalar: ${k.ad}`)).map(r => qid(r.x));
  }
  log('3/5 Ödüller…');
  H.odul = {};
  for (const o of P.ODULLER) {
    const q = H.cozum.odul[o.key]; if (!q) continue;
    H.odul[o.key] = (await sparql(`SELECT DISTINCT ?x WHERE { ?x wdt:P166 wd:${q} . }`, `ödül: ${o.ad}`)).map(r => qid(r.x));
  }
  await meta([...Object.values(H.kadro).flat(), ...Object.values(H.hoca).flat(), ...Object.values(H.odul).flat()], H.ent);
  save();

  log('4/5 Ünlü oyuncu ve hocaların kulüpleri…');
  H.kisi = {};
  const oy = unluler(H, P.UNLU_OYUNCU, 'kadro'), ho = unluler(H, P.UNLU_HOCA, 'hoca');
  for (const b of chunk(oy, 40))
    for (const r of await sparql(`SELECT ?p ?c WHERE { VALUES ?p { ${vals(b)} } ?p wdt:P54 ?c . }`, 'oyuncu kulüpleri'))
      ((H.kisi[qid(r.p)] ||= {}).kulupler ||= []).push(qid(r.c));
  for (const b of chunk(ho, 40))
    for (const r of await sparql(`SELECT ?p ?c WHERE { VALUES ?p { ${vals(b)} } { ?c p:P286/ps:P286 ?p } UNION { ?p wdt:P6087 ?c } }`, 'hoca kulüpleri'))
      ((H.kisi[qid(r.p)] ||= {}).calistirdigi ||= []).push(qid(r.c));
  await meta(Object.values(H.kisi).flatMap(k => [...(k.kulupler || []), ...(k.calistirdigi || [])]), H.ent);
  save();
  return H;
}

async function main() {
  const H = await hamVeri();
  const ay = new Date().toLocaleDateString('tr-TR', { month: 'long', year: 'numeric' });
  let cands = build(H, P, { not: `Wikidata, ${ay}` });
  if (SADECE) cands = cands.filter(c => SADECE.includes(c.tpl));
  log(`   ${cands.length} aday soru`);

  const qs = [...new Set(cands.flatMap(c => c.a.map(x => x.q)))];
  if (MODE === 'pv') {
    log(`5/5 Wikipedia görüntülemeleri (${qs.length} kişi/kulüp, tr+en)…`);
    await pool(qs, 8, async q => { const e = H.ent[q]; e.pvTr = await pageviews('tr.wikipedia', e.trT); e.pvEn = await pageviews('en.wikipedia', e.enT); },
      (d, n) => { if (d % 250 === 0 || d === n) log(`   ${d}/${n}`); });
    flushPV();
  }
  const info = q => H.ent[q] || {};
  const qsFinal = cands.map(c => scoreQuestion(c, info, { mode: MODE, K }));

  // Mevcut bankayla çakışma
  const bank = fs.existsSync(HTML) ? bankaOku(fs.readFileSync(HTML, 'utf8')) : [];
  const mevcut = new Map(bank.map(b => [soruAnahtari(b.q), b.id]));
  for (const q of qsFinal) { const m = mevcut.get(soruAnahtari(q.q)); if (m) q._meta.mevcut = m; }

  const out = path.join(DIR, 'out'); fs.mkdirSync(out, { recursive: true });
  const tarih = new Date().toISOString().slice(0, 10);
  const jf = path.join(out, `aday-${tarih}.json`), mf = path.join(out, `aday-${tarih}.md`);
  fs.writeFileSync(jf, JSON.stringify(qsFinal.map(q => ({ onay: true, sil: [], ...q })), null, 1));
  fs.writeFileSync(mf, rapor(qsFinal, H, MODE));
  log(`\nBitti: ${qsFinal.length} soru\n  ${path.relative(process.cwd(), jf)}\n  ${path.relative(process.cwd(), mf)}`);
}

function rapor(qs, H, mode) {
  const d = dagilim(qs), dN = dagilim(qs.filter(q => q.d === 'N'));
  const satir = o => Object.entries(o).map(([k, v]) => `${k}:${v}%`).join(' · ');
  const L = [];
  L.push(`# Aday sorular (${qs.length})`, '');
  L.push(`Bilinirlik kaynağı: **${mode === 'pv' ? 'Wikipedia görüntülemeleri (tr+en) + dil sayısı' : 'yalnızca dil sayısı (--pv-yok)'}**`, '');
  L.push('Kademe dağılımı (t=Burun dibi, o=Direkten, s=Füze, p=Panenka, d=DOKSAN):', '');
  L.push(`- Hedef (TopBinz, oyuncuların verdiği cevaplar): ${satir(HEDEF)}`);
  L.push(`- Normal sorular, cevaplar bilinirlik oranında seçilirse: ${satir(dN.secim)}`);
  L.push(`- Tüm sorular, her cevap eşit sayılırsa: ${satir(d.uniform)}`, '');
  L.push('Dağılım "t" tarafına yığılıyorsa `--K` değerini büyüt, "d" tarafına yığılıyorsa küçült.', '');
  if (H.cozumUyari?.length) L.push('## Çözümleme uyarıları', '', ...H.cozumUyari.map(x => `- ${x}`), '');
  L.push('## Çözülen öğeler (yanlışsa params.mjs içinde q:\'Q…\' ile sabitle)', '');
  for (const [tip, m] of Object.entries(H.cozum)) L.push(`- **${tip}**: ` + Object.entries(m).map(([k, q]) => `${k}=${q}`).join(', '));
  L.push('', '## Sorular', '', 'İnceleme: `.json` dosyasında istemediğin soruda `"onay": false` yap, yanlış cevapları `"sil": ["İsim"]` listesine yaz.', '');
  const byTpl = {};
  for (const q of qs) (byTpl[q._meta.tpl] ||= []).push(q);
  for (const [tpl, list] of Object.entries(byTpl)) {
    L.push(`### ${tpl} (${list.length})`, '');
    for (const q of list) {
      const ad = q.a.map(a => a.split('|')[0]);
      const em = q.r.map(r => tierOf(r).e).join('');
      const nadir = ad.map((a, i) => `${a} (${q.r[i]})`);
      L.push(`**${q.id}** · ${q.q} · ${q.a.length} cevap · ${q.d === 'N' ? 'Normal' : 'Niş'}${q._meta.mevcut ? ` · ♻️ mevcut "${q._meta.mevcut}" yerine geçer` : ''}`);
      L.push(`${em}`);
      L.push(`- En bilinen: ${nadir.slice(0, 5).join(', ')}`);
      if (ad.length > 5) L.push(`- En nadir: ${nadir.slice(-5).join(', ')}`);
      for (const u of q._meta.uyarilar) L.push(`- ⚠️ ${u}`);
      L.push('');
    }
  }
  return L.join('\n');
}

if (process.argv[1] === import.meta.filename) main().catch(e => { console.error('\nHATA:', e.message); process.exit(1); });

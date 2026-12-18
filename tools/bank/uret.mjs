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
import { sparql, qid, pageviews, flushPV, pool } from './lib/wd.mjs';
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
  odul2: ['Q618779', 'Q1407225'],   // doğrudan tip; eşleşmezse ilk arama sonucu alınır ve raporda uyarı çıkar
};
// Ülke ve ödüller: tüm etiketler tek sorguda (etiket ya da takma ad tam eşleşmesi), tip filtresi, en çok dilde makalesi olan
async function cozEtiket(items, tip) {
  const res = {}, uyar = [], ara = items.filter(it => !it.q);
  for (const it of items) if (it.q) res[it.key] = it.q;
  const tipKosul = tip === 'odul'
    ? 'OPTIONAL { ?x wdt:P31/wdt:P279* wd:Q618779 . BIND(wd:Q618779 AS ?t) }'
    : 'OPTIONAL { ?x wdt:P31 ?t }';
  const rows = await sparql(`SELECT ?lab ?x ?sl ?t WHERE {
  VALUES ?lab { ${ara.map(it => JSON.stringify(it.ara) + '@en').join(' ')} }
  ?x rdfs:label|skos:altLabel ?lab . ?x wikibase:sitelinks ?sl . ${tipKosul} }`, `çöz: ${tip} (${ara.length})`);
  const tipler = tip === 'odul' ? ['Q618779'] : TIP.ulke;
  for (const it of ara) {
    const c = new Map();
    for (const r of rows) if (r.lab === it.ara) { const x = qid(r.x); const o = c.get(x) || { sl: +r.sl, t: new Set() }; if (r.t) o.t.add(qid(r.t)); c.set(x, o); }
    const ok = [...c.entries()].filter(([, o]) => tipler.some(t => o.t.has(t))).sort((a, b) => b[1].sl - a[1].sl);
    if (ok.length) res[it.key] = ok[0][0];
  }
  // Etiketle bulunamayanlar için arama servisine düş
  const kalan = ara.filter(it => !res[it.key]);
  if (kalan.length) {
    const r2 = await coz(kalan, tip === 'odul' ? 'odul2' : tip, true);
    Object.assign(res, r2.res); uyar.push(...r2.uyar.map(u => u + ' (aramayla)'));
  }
  return { res, uyar };
}

async function coz(items, tip, enBuyuk) {
  const res = {}, uyar = [];
  for (const it of items) {
    if (it.q) { res[it.key] = it.q; continue; }
    // Arama SPARQL içindeki EntitySearch servisiyle yapılır (ayrı arama API'si hız sınırına takılıyor)
    const rows = await sparql(`SELECT ?x ?ord ?sl ?t WHERE {
  SERVICE wikibase:mwapi { bd:serviceParam wikibase:endpoint "www.wikidata.org" ; wikibase:api "EntitySearch" ;
    mwapi:search ${JSON.stringify(it.ara)} ; mwapi:language "en" ; mwapi:limit "15" .
    ?x wikibase:apiOutputItem mwapi:item . ?ord wikibase:apiOrdinal true . }
  OPTIONAL { ?x wikibase:sitelinks ?sl } OPTIONAL { ?x wdt:P31 ?t } }`, `çöz: ${it.ara}`);
    const info = new Map();
    for (const r of rows) { const x = qid(r.x); const o = info.get(x) || { ord: +r.ord, sl: +r.sl || 0, t: new Set() }; if (r.t) o.t.add(qid(r.t)); info.set(x, o); }
    const ids = [...info.keys()].sort((a, b) => info.get(a).ord - info.get(b).ord);
    if (!ids.length) { uyar.push(`bulunamadı: ${it.ara}`); continue; }
    if (!TIP[tip]) { res[it.key] = ids[0]; continue; }
    let ok = ids.filter(x => info.get(x) && TIP[tip].some(t => info.get(x).t.has(t)));
    if (enBuyuk) ok.sort((a, b) => info.get(b).sl - info.get(a).sl);
    if (!ok.length) { ok = ids; uyar.push(`tip doğrulanamadı, ilk sonuç alındı: ${it.ara} → ${ids[0]}`); }
    res[it.key] = ok[0];
  }
  return { res, uyar };
}

// ---------- 2) Varlık bilgisi (etiket, makale, dil sayısı, uyruk, mevki…) ----------
async function meta(qs, ent) {
  // Çapraz çarpım üretmeyen "x, özellik, değer" satırları: WDQS işlem bütçesini korur
  const need = [...new Set(qs)].filter(q => !ent[q]), N = 250, parts = chunk(need, N);
  for (const [bi, b] of parts.entries()) {
    const rows = await sparql(`
SELECT ?x ?p ?v ?lg WHERE {
  VALUES ?x { ${vals(b)} }
  { ?x wikibase:sitelinks ?v . BIND("sl" AS ?p) }
  UNION { ?x rdfs:label ?v . FILTER(LANG(?v) IN ("tr", "en", "mul")) BIND("L" AS ?p) BIND(LANG(?v) AS ?lg) }
  UNION { ?x skos:altLabel ?v . FILTER(LANG(?v) IN ("tr", "en", "mul")) BIND("A" AS ?p) }
  UNION { ?a schema:about ?x ; schema:isPartOf <https://tr.wikipedia.org/> ; schema:name ?v . BIND("trT" AS ?p) }
  UNION { ?a schema:about ?x ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?v . BIND("enT" AS ?p) }
  UNION { ?x wdt:P1532 ?v . BIND("ns" AS ?p) }
  UNION { ?x wdt:P27 ?v . BIND("cit" AS ?p) }
  UNION { ?x wdt:P31 ?v . BIND("types" AS ?p) }
  UNION { ?x wdt:P413 ?v . BIND("pos" AS ?p) }
  UNION { ?x wdt:P106 ?v . BIND("occ" AS ?p) }
}`, `varlık bilgisi ${bi + 1}/${parts.length}`);
    for (const q of b) ent[q] ||= { sl: 0, alts: [], ns: [], cit: [], types: [], pos: [], occ: [] };
    for (const r of rows) {
      const e = ent[qid(r.x)]; if (!e) continue;
      if (r.p === 'sl') e.sl = +r.v;
      else if (r.p === 'L') e[r.lg === 'tr' ? 'trL' : r.lg === 'en' ? 'enL' : 'mulL'] = r.v;
      else if (r.p === 'A') e.alts.push(r.v);
      else if (r.p === 'trT' || r.p === 'enT') e[r.p] = r.v;
      else e[r.p].push(qid(r.v));
    }
    // "mul" (dilden bağımsız) etiket: tr/en yoksa İngilizce yerine geçer
    for (const q of b) { const e = ent[q]; if (!e.enL && e.mulL) e.enL = e.mulL; delete e.mulL; }
  }
}

async function hamVeri() {
  const f = path.join(DIR, 'cache', 'ham.json');
  const H = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : { ent: {} };
  const save = () => fs.writeFileSync(f, JSON.stringify(H));
  log('1/5 Parametreler çözülüyor…');
  const a = await coz(P.KULUPLER, 'kulup', true), b = await cozEtiket(P.ULKELER, 'ulke'), c = await cozEtiket(P.ODULLER, 'odul');
  H.cozum = { kulup: a.res, ulke: b.res, odul: c.res };
  H.cozumUyari = [...a.uyar, ...b.uyar, ...c.uyar];

  log('2/5 Kadrolar ve teknik direktörler…');
  H.kadro = {}; H.hoca = {};
  const kq = P.KULUPLER.filter(k => H.cozum.kulup[k.key]), byQ = Object.fromEntries(kq.map(k => [H.cozum.kulup[k.key], k.key]));
  for (const [i, b] of chunk(kq, 5).entries())
    for (const r of await sparql(`SELECT DISTINCT ?c ?x WHERE { VALUES ?c { ${vals(b.map(k => H.cozum.kulup[k.key]))} } ?x wdt:P54 ?c ; wdt:P106 wd:Q937857 . }`, `kadrolar ${i + 1}/${Math.ceil(kq.length / 5)}`))
      (H.kadro[byQ[qid(r.c)]] ||= []).push(qid(r.x));
  for (const r of await sparql(`SELECT DISTINCT ?c ?x WHERE { VALUES ?c { ${vals(Object.keys(byQ))} } { ?c p:P286/ps:P286 ?x } UNION { ?x wdt:P6087 ?c } }`, 'teknik direktörler'))
    (H.hoca[byQ[qid(r.c)]] ||= []).push(qid(r.x));
  log('3/5 Ödüller…');
  H.odul = {};
  const oq = Object.fromEntries(P.ODULLER.filter(o => H.cozum.odul[o.key]).map(o => [H.cozum.odul[o.key], o.key]));
  if (Object.keys(oq).length)
    for (const r of await sparql(`SELECT DISTINCT ?o ?x WHERE { VALUES ?o { ${vals(Object.keys(oq))} } ?x wdt:P166 ?o . }`, 'ödüller'))
      (H.odul[oq[qid(r.o)]] ||= []).push(qid(r.x));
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
    await pool(qs, 4, async q => { const e = H.ent[q]; e.pvTr = await pageviews('tr.wikipedia', e.trT); e.pvEn = await pageviews('en.wikipedia', e.enT); },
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

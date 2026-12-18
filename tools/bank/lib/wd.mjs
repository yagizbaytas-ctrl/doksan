// Wikidata SPARQL, Wikidata arama ve Wikimedia görüntüleme API'si için küçük istemci.
// Her yanıt cache/ altına yazılır; script'i yeniden çalıştırmak ağa tekrar gitmez.
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';

// Wikimedia, istemcinin kendini tanıtmasını istiyor. İletişim bilgisi eklemek istersen DOKSAN_UA ile ver.
const UA = process.env.DOKSAN_UA || 'DoksanBankBuilder/0.1 (kisisel futbol bilgi oyunu; Node.js)';
export const CACHE = path.resolve(import.meta.dirname, '../cache');
fs.mkdirSync(path.join(CACHE, 'sparql'), { recursive: true });
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function req(url, opts = {}, tries = 5) {
  for (let k = 0; ; k++) {
    let res;
    try { res = await fetch(url, { ...opts, headers: { 'User-Agent': UA, ...(opts.headers || {}) }, signal: AbortSignal.timeout(90000) }); }
    catch (e) { if (k >= tries) throw e; await sleep(2000 * 2 ** k); continue; }
    if (res.status === 429 || res.status >= 500) {
      const body = await res.text();
      if (/TimeoutException|timeout/i.test(body) && res.status !== 429) throw new Error(`Sorgu 60 sn sınırını aştı: ${url.slice(0, 80)}`);
      if (k >= tries) throw new Error(`${res.status} ${url.slice(0, 120)}`);
      const ra = +res.headers.get('retry-after') || 0, ms = Math.min(120000, Math.max(ra * 1000, 2000 * 2 ** k));
      process.stderr.write(`    ↻ ${res.status} (${new URL(url).host}), ${Math.round(ms / 1000)} sn bekleniyor\n`);
      await sleep(ms); continue;
    }
    return res;
  }
}

// ---- SPARQL (query.wikidata.org): istemci başına dakikada 60 sn işlem bütçesi var, sırayla ve aralıklı gideriz
let lastQ = 0;
export async function sparql(query, label = 'sorgu') {
  const h = createHash('sha1').update(query).digest('hex'), f = path.join(CACHE, 'sparql', h + '.json');
  if (fs.existsSync(f)) return JSON.parse(fs.readFileSync(f, 'utf8'));
  const wait = lastQ + 1000 - Date.now(); if (wait > 0) await sleep(wait);
  process.stderr.write(`  · ${label}\n`);
  const res = await req('https://query.wikidata.org/sparql', {
    method: 'POST',
    headers: { Accept: 'application/sparql-results+json', 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ query }),
  });
  lastQ = Date.now();
  if (!res.ok) throw new Error(`SPARQL ${res.status} (${label}): ${(await res.text()).slice(0, 400)}`);
  const j = await res.json();
  const rows = j.results.bindings.map(b => Object.fromEntries(Object.entries(b).map(([k, v]) => [k, v.value])));
  fs.writeFileSync(f, JSON.stringify(rows));
  return rows;
}
export const qid = uri => String(uri).replace(/^.*\//, '');

// ---- Arama (www.wikidata.org)
const SEARCH_F = path.join(CACHE, 'arama.json');
const SEARCH = fs.existsSync(SEARCH_F) ? JSON.parse(fs.readFileSync(SEARCH_F, 'utf8')) : {};
export async function search(text, lang = 'en') {
  const key = lang + '|' + text;
  if (SEARCH[key]) return SEARCH[key];
  const u = new URL('https://www.wikidata.org/w/api.php');
  u.search = new URLSearchParams({ action: 'wbsearchentities', search: text, language: lang, uselang: lang, type: 'item', limit: '15', format: 'json' });
  const res = await req(u);
  if (!res.ok) throw new Error(`Arama ${res.status}: ${text}`);
  const ids = (await res.json()).search.map(x => x.id);
  SEARCH[key] = ids; fs.writeFileSync(SEARCH_F, JSON.stringify(SEARCH));
  return ids;
}

// ---- Görüntüleme (wikimedia.org REST): son 12 tam ay, insan kullanıcılar
const PV_F = path.join(CACHE, 'goruntuleme.json');
const PV = fs.existsSync(PV_F) ? JSON.parse(fs.readFileSync(PV_F, 'utf8')) : {};
let pvDirty = 0;
const savePV = () => { fs.writeFileSync(PV_F, JSON.stringify(PV)); pvDirty = 0; };
const ymd = d => `${d.getUTCFullYear()}${String(d.getUTCMonth() + 1).padStart(2, '0')}${String(d.getUTCDate()).padStart(2, '0')}00`;
function range12() {
  const now = new Date(), end = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), 0));
  const start = new Date(Date.UTC(end.getUTCFullYear(), end.getUTCMonth() - 11, 1));
  return [ymd(start), ymd(end)];
}
export async function pageviews(project, title) {
  if (!title) return 0;
  const key = project + '|' + title;
  if (key in PV) return PV[key];
  const [s, e] = range12();
  const t = encodeURIComponent(title.replace(/ /g, '_'));
  const res = await req(`https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/${project}/all-access/user/${t}/monthly/${s}/${e}`);
  let v = 0;
  if (res.ok) v = (await res.json()).items.reduce((a, x) => a + x.views, 0);
  else if (res.status !== 404) throw new Error(`Görüntüleme ${res.status}: ${title}`);
  PV[key] = v;
  if (++pvDirty >= 200) savePV();
  return v;
}
export const flushPV = savePV;

export async function pool(items, n, fn, onTick) {
  let i = 0, done = 0;
  await Promise.all(Array.from({ length: n }, async () => {
    while (i < items.length) { const k = i++; await fn(items[k], k); if (onTick) onTick(++done, items.length); }
  }));
}

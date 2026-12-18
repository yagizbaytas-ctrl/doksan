// Ham Wikidata verisinden aday soru üretimi. Ağ yok, tamamen yerel kesişimler.
import { norm, slug, tr } from './tr.mjs';

export const Q_FUTBOLCU = 'Q937857', Q_KULUP = 'Q476028', Q_MILLI = 'Q6979593', Q_KALECI = 'Q201330';
// Altyapı, B takımı, kadın takımı gibi ayrı öğeler "kulüp" cevabı olarak istenmez
const ALT_TAKIM_SON = / (?:B|C|II|III)$/;   // büyük harf duyarlı: "Chelsea F.C." içindeki C sayılmaz
const ALT_TAKIM = /\b(U-?\d{2}|Under-?\d{2}|Jong|Castilla|Youth|Reserves?|Primavera|Juvenil|Academy|Akademi|Atl[eè]tic|Promesas|Amateure|Women|Ladies|F[ée]minin|Femenin[oa]|Frauen|Kadın|Altyapı)\b/i;
const ON_EK = /^(?:1\.\s*)?(?:F\.?C\.?|A\.?F\.?C\.?|A\.?C\.?|A\.?S\.?|S\.?S\.?C\.?|S\.?L\.?|S\.?C\.?|C\.?F\.?|R\.?C\.?D?|C\.?A\.?|C\.?D\.?|S\.?V\.?|VfB|VfL|TSG|S\.?S\.?|U\.?S\.?|ACF|OGC|AJ|LOSC|RCD|SD|UD|CD)\s+/i;
const SON_EK = /\s+(?:F\.?C\.?|A\.?F\.?C\.?|S\.?K\.?|J\.?K\.?|C\.?F\.?|S\.?C\.?|A\.?Ş\.?|F\.?K\.?|Futbol Kulübü|Spor Kulübü|Football Club|Calcio|\([^)]*\))$/i;
const LATIN = /^[\p{Script=Latin}\d\s.'’\-&]+$/u;

export function kisaKulupAdi(ad) {
  let s = String(ad).trim(), prev;
  do { prev = s; s = s.replace(SON_EK, '').trim(); } while (s !== prev);
  const t = s.replace(ON_EK, '').trim();
  return t.length >= 3 && !/^PSV$/i.test(s.split(' ')[0]) ? t : s;
}
const ham = e => e && (e.trL || e.enL);
export const isClub = e => !!e && e.types?.includes(Q_KULUP) && !e.types.includes(Q_MILLI) && ![e.enL, e.trL].some(l => l && (ALT_TAKIM.test(l) || ALT_TAKIM_SON.test(l)));
const uyruk = e => (e.ns?.length ? e.ns : e.cit) || [];

function cevap(q, e, tur) {
  const lab = ham(e);
  if (!lab || /^Q\d+$/.test(lab) || !LATIN.test(lab)) return null;
  const ad = tur === 'kulup' ? kisaKulupAdi(lab) : lab;
  const pool = [e.trL, e.enL, ...(e.alts || [])].filter(Boolean);
  if (tur === 'kulup') pool.push(...pool.map(kisaKulupAdi));
  const seen = new Set([norm(ad)]), alts = [];
  for (const x of pool.sort((a, b) => a.length - b.length)) {
    const n = norm(x);
    if (!n || n.length < 3 || x.length > 30 || x.includes('|') || !LATIN.test(x) || seen.has(n)) continue;
    seen.add(n); alts.push(x);
    if (alts.length >= 4) break;
  }
  return { q, ad, alts };
}

export function build(ham_, P, { not = 'Wikidata' } = {}) {
  const { cozum, kadro, hoca, kisi, odul, ent } = ham_;
  const E = q => ent[q];
  const out = [];
  const push = (tpl, id, q, qs, tur, uyarilar = []) => {
    const [min, max] = P.SINIR[tpl];
    const a = [...new Set(qs)].map(x => E(x) && cevap(x, E(x), tur)).filter(Boolean);
    if (a.length < min || a.length > max) return;
    out.push({ id, q, n: not, tpl, uyarilar, a });
  };
  const kulupler = P.KULUPLER.filter(c => cozum.kulup[c.key] && kadro[c.key]);
  const ulkeler = P.ULKELER.filter(u => cozum.ulke[u.key]);
  const futbolcu = q => E(q)?.occ?.includes(Q_FUTBOLCU) ?? true;

  // 1) Kulüp × uyruk
  for (const c of kulupler) for (const u of ulkeler) {
    const uq = cozum.ulke[u.key];
    push('ku', `ku-${c.key}-${u.key}`, `${c.bulunma} forma giymiş bir ${u.sifat} futbolcu`,
      kadro[c.key].filter(q => E(q) && uyruk(E(q)).includes(uq)), 'kisi');
  }
  // 2) Kulüp × kulüp
  for (let i = 0; i < kulupler.length; i++) for (let j = i + 1; j < kulupler.length; j++) {
    const A = kulupler[i], B = kulupler[j], sb = new Set(kadro[B.key]);
    push('kk', `kk-${A.key}-${B.key}`, `Hem ${A.ad} hem ${B.ad} formasını giymiş bir futbolcu`,
      kadro[A.key].filter(q => sb.has(q)), 'kisi');
  }
  // 3) Kulüpte kaleci
  for (const c of kulupler)
    push('kg', `kg-${c.key}`, `${c.bulunma} forma giymiş bir kaleci`,
      kadro[c.key].filter(q => E(q)?.pos?.includes(Q_KALECI)), 'kisi');
  // 4) Kulübü çalıştıran teknik direktörler
  for (const c of kulupler) if (hoca[c.key])
    push('kh', `kh-${c.key}`, `${c.belirtme} çalıştırmış bir teknik direktör`, hoca[c.key], 'kisi');
  // 5–6) Ünlü oyuncunun / teknik direktörün kulüpleri
  for (const [pq, k] of Object.entries(kisi || {})) {
    const e = E(pq); const ad = ham(e); if (!ad) continue;
    const u = ['otomatik Türkçe ek: okunuşa göre kontrol et'];
    if (k.kulupler?.length) push('ok', `ok-${slug(ad)}`, `${tr.ilgi(ad)} forma giydiği bir kulüp`, k.kulupler.filter(q => isClub(E(q))), 'kulup', u);
    if (k.calistirdigi?.length) push('hk', `hk-${slug(ad)}`, `${tr.ilgi(ad)} çalıştırdığı bir kulüp`, k.calistirdigi.filter(q => isClub(E(q))), 'kulup', u);
  }
  // 7) Ödüller ve ödül × uyruk
  for (const o of P.ODULLER) {
    const list = (odul?.[o.key] || []).filter(futbolcu);
    if (!list.length) continue;
    push('od', `od-${o.key}`, `${o.ad} kazanmış bir futbolcu`, list, 'kisi');
    for (const u of ulkeler)
      push('od', `od-${o.key}-${u.key}`, `${o.ad} kazanmış bir ${u.sifat} futbolcu`,
        list.filter(q => E(q) && uyruk(E(q)).includes(cozum.ulke[u.key])), 'kisi');
  }
  return out;
}

// Ünlü kişiler: kadrolardan/hoca listelerinden en çok dilde makalesi olanlar
export function unluler(ham_, n, kaynak) {
  const all = new Set(Object.values(ham_[kaynak]).flat());
  return [...all].filter(q => ham_.ent[q]).sort((a, b) => ham_.ent[b].sl - ham_.ent[a].sl).slice(0, n);
}

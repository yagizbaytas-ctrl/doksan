// Bilinirlik → puan. Saf fonksiyonlar (ağ yok), test/test.mjs ile sınanır.
import { norm } from './tr.mjs';

// Oyundaki TIERS ile aynı alt sınırlar: BURUN DİBİ, DİREKTEN, FÜZE, PANENKA, DOKSAN
export const TIERS = [{ k: 't', min: 0, e: '⚽' }, { k: 'o', min: 25, e: '🥅' }, { k: 's', min: 50, e: '🚀' }, { k: 'p', min: 70, e: '🎩' }, { k: 'd', min: 85, e: '🎯' }];
export const tierOf = pts => [...TIERS].reverse().find(t => pts >= t.min);
// TopBinz'in gözlenen dağılımı (Normal sorular): bkz. araştırma raporu
export const HEDEF = { t: 16, o: 34, s: 24, p: 9, d: 16 };

// Bilinirlik ağırlığı. pv: son 12 ayın Wikipedia görüntülemesi; sl: kaç dilde makalesi var.
// Türkçe Wikipedia'ya ağırlık: Süper Lig'de oynamış bir yabancı Türk taraftar için daha tanınır.
export function weight({ pvTr = 0, pvEn = 0, sl = 0 }, mode = 'pv') {
  if (mode === 'sl') return (1 + sl) ** 2;           // görüntüleme verisi yoksa kaba yedek
  return (1 + pvTr) ** 0.6 * (1 + pvEn) ** 0.3 * (1 + sl) ** 0.1;
}

// Pay s = w/Σw → puan = K·log10(1/s), 10..100 arası. Oyunda "1/N" = 10^(puan/K).
export function rOf(ws, K = 33.3) {
  const S = ws.reduce((x, y) => x + y, 0) || 1;
  return ws.map(w => Math.min(100, Math.max(10, Math.round(K * Math.log10(S / Math.max(w, 1e-9))))));
}

// Normal: uzun listede en az 5 "bilinen" (puanı < 50) cevap, ya da kısa listede bile en az 3 iyi bilinen (puanı < 40) cevap.
// Değilse Niş (yalnızca odada Niş/Karışık ayarında çıkar).
export function zorluk(r) {
  const uzun = r.length >= 15 && r.filter(x => x < 50).length >= 5;
  const kisaAmaBilinir = r.filter(x => x < 40).length >= 3;
  return uzun || kisaAmaBilinir ? 'N' : 'X';
}

// Aday soru + varlık bilgisi + görüntülemeler → oyunun banka satırı
// cand: {id,q,n,tpl,uyarilar,a:[{q,ad,alts}]}; info(qid) → {pvTr,pvEn,sl,trT,enT}
export function scoreQuestion(cand, info, { mode = 'pv', K = 33.3 } = {}) {
  // Aynı ada sahip iki farklı varlık (iki ayrı "Fernando") oyunda ayırt edilemez: tek cevapta birleşir
  const byName = new Map();
  for (const x of cand.a) {
    const k = norm(x.ad), w = weight(info(x.q), mode);
    const cur = byName.get(k);
    if (cur) { cur.w += w; cur.qs.push(x.q); for (const a of x.alts) if (!cur.alts.includes(a)) cur.alts.push(a); }
    else byName.set(k, { ad: x.ad, alts: [...x.alts], w, qs: [x.q] });
  }
  const list = [...byName.values()].sort((a, b) => b.w - a.w);   // en bilinen başta (oyunun yedek formülüyle uyumlu)
  const r = rOf(list.map(x => x.w), K);
  const uyarilar = [...(cand.uyarilar || [])];
  const makalesiz = list.filter(x => x.qs.every(q => { const i = info(q); return !i.trT && !i.enT; })).length;
  if (makalesiz) uyarilar.push(`${makalesiz} cevabın tr/en Wikipedia makalesi yok`);
  if (list.length < cand.a.length) uyarilar.push(`${cand.a.length - list.length} aynı isimli cevap birleştirildi`);
  return {
    id: cand.id, q: cand.q, n: cand.n,
    a: list.map(x => [x.ad, ...x.alts].join('|')),
    r, d: zorluk(r),
    _meta: { tpl: cand.tpl, qids: list.map(x => x.qs), uyarilar },
  };
}

// Kademe dağılımı (%): "uniform" = her cevap eşit; "secim" = cevaplar bilinirlik payı oranında seçilseydi
export function dagilim(questions) {
  const u = { t: 0, o: 0, s: 0, p: 0, d: 0 }, s = { ...u };
  let nu = 0;
  for (const q of questions) {
    // pay, puandan geri çözülür: s ≈ 10^(-r/K)
    const sh = q.r.map(x => 10 ** (-x / 33.3)), S = sh.reduce((a, b) => a + b, 0);
    q.r.forEach((x, i) => { const k = tierOf(x).k; u[k]++; nu++; s[k] += sh[i] / S; });
  }
  const pct = (o, n) => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, Math.round(100 * v / (n || 1))]));
  return { uniform: pct(u, nu), secim: pct(s, questions.length) };
}

// Türkçe yardımcılar: oyundaki normalize ile aynı kurallar ve özel isimlere ek getirme.

const XMAP = { 'ı': 'i', 'ø': 'o', 'æ': 'ae', 'œ': 'oe', 'ß': 'ss', 'ł': 'l', 'đ': 'd', 'ð': 'd', 'þ': 'th' };
// index.html içindeki normT / norm ile birebir aynı olmalı
export const normT = s => String(s).toLocaleLowerCase('tr').replace(/[ıøæœßłđðþ]/g, c => XMAP[c])
  .normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
export const norm = s => normT(s).replace(/ /g, '');
export const slug = s => normT(s).replace(/ /g, '-').slice(0, 24);

const BACK = 'aıou', VOWELS = 'aeıioöuü', HARD = 'fstkçşhp';
function lastVowel(w) {
  const s = String(w).toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-zçğıöşü]/g, '');
  for (let i = s.length - 1; i >= 0; i--) if (VOWELS.includes(s[i])) return s[i];
  return 'e';
}
const lastChar = w => String(w).toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-zçğıöşü]/g, '').slice(-1);
const four = v => ('aı'.includes(v) ? 'ı' : 'ei'.includes(v) ? 'i' : 'ou'.includes(v) ? 'u' : 'ü');

// Yazıma göre tahmin eder; yabancı isimlerde okunuş farklı olabilir (Zidane'ın / Zidane'nin), bu yüzden
// otomatik ek alan sorular inceleme raporunda işaretlenir.
export const tr = {
  bulunma(name) { const v = lastVowel(name), c = lastChar(name); return `${name}'${HARD.includes(c) ? 't' : 'd'}${BACK.includes(v) ? 'a' : 'e'}`; },
  belirtme(name) { const v = lastVowel(name), c = lastChar(name); return `${name}'${VOWELS.includes(c) ? 'y' : ''}${four(v)}`; },
  ilgi(name) { const v = lastVowel(name), c = lastChar(name); return `${name}'${VOWELS.includes(c) ? 'n' : ''}${four(v)}n`; },
};

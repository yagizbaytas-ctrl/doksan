// index.html içindeki <script id="bankData"> bloğunu okuma/yazma
import { normT } from './tr.mjs';

const RE = /(<script id="bankData" type="application\/json">)([\s\S]*?)(<\/script>)/;
export function bankaOku(html) {
  const m = html.match(RE);
  if (!m) throw new Error('index.html içinde bankData bulunamadı');
  return JSON.parse(m[2]);
}
export function bankaYaz(html, bank) {
  const json = JSON.stringify(bank).replace(/</g, '\\u003c');   // </script> kaçışı
  return html.replace(RE, (_, a, __, c) => a + json + c);
}
// "Galatasaray'da forma giymiş bir Brezilyalı" ile "... Brezilyalı futbolcu" aynı soru sayılır
export const soruAnahtari = q => normT(q).replace(/\b(futbolcu|bir|forma|formasini|giymis|giydigi|oynamis|oynadigi)\b/g, '').replace(/\s+/g, ' ').trim();

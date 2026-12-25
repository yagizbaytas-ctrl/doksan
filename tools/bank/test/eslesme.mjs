#!/usr/bin/env node
// Oyundaki cevap eşleştirmesini (index.html → resolve) gerçek bankayla dener.
//   node tools/bank/test/eslesme.mjs
// Beklenen: cevabın asıl adı · null = kabul edilmemeli · '?' = "Hangisini kastettin?" listesi açılmalı
import fs from 'node:fs';
import { bankaOku } from '../lib/banka.mjs';

const html = fs.readFileSync(new URL('../../../index.html', import.meta.url), 'utf8');
const BANK = bankaOku(html);
const kod = html.slice(html.indexOf('const XMAP='), html.indexOf('// ================= PUANLAMA'));
const { resolve, canon } = new Function('BANK', kod + ';return{resolve,canon}')(BANK);

const DENEME = {
  // sayılar ve sıra
  dizilis: { '4-4-2': '4-4-2', '442': '4-4-2', '4 2 4': '4-2-4', '4-2-3-1': '4-2-3-1', '4-3-2': null, '2-4-4': null },
  ligad: { 'serie a': 'Serie A', 'serie b': null, 'ligue 1': 'Ligue 1', 'ligue 2': null, 'bundesliga': 'Bundesliga', 'bundesliga 2': null, 'premier league': 'Premier Lig' },
  futboloyunu: { 'fifa 23': 'FIFA', 'pes 6': 'PES', 'fm 2012': 'Football Manager', 'cm 4': 'Championship Manager' },
  // ekler ve kısaltmalar
  stadpl: { 'anfield stadı': 'Anfield', 'old trafford stadyumu': 'Old Trafford' },
  pllakap: { 'the gunners': 'Gunners', 'red devils': 'Red Devils' },
  atletikad: { 'athletic bilbao': 'Athletic Bilbao', 'bilbao athletic': 'Bilbao Athletic' },
  // aynı kişinin farklı adları, parçalar, sesletim
  'ct-che': { 'obi mikel': 'Mikel John Obi', 'drogba': 'Didier Drogba', 'ake': 'Nathan Aké' },
  'eu-kk-610-131': { 'de boer': '?', 'frenkie de jong': 'Frenkie de Jong', 'kruyf': 'Johan Cruyff' },
  'eu-kk-506-46': { 'baggio': 'Roberto Baggio', 'kapello': null },
  // oynadığı ya da çalıştırdığı kulüpler
  'oc-gerrard': { 'galaxy': 'LA Galaxy', 'glasgow rangers': 'Rangers', 'al ettifaq': 'Al-Ittifaq', 'al ittihad': null },
  'oc-lenrique': { 'sporting gijon': 'Sporting Gijón', 'selta vigo': 'Celta Vigo', 'atletico madrid': null },
  'oc-schuster': { 'şahtar': 'Shakhtar Donetsk', 'fortuna köln': 'Fortuna Köln', 'köln': 'Köln' },
  'oc-klinsmann': { 'stuttgart': 'Stuttgart', 'stuttgarter kickers': 'Stuttgarter Kickers' },
  'oc-mascherano': { 'inter miami': 'Inter Miami', 'inter': null, 'river': 'River Plate' },
  'kl-mahrez': { 'el ehli': 'Al-Ahli', 'al ahli': 'Al-Ahli', 'lester': 'Leicester City' },
  'kl-cengiz': { 'lafc': 'Los Angeles FC', 'çorum': 'Çorum FK', 'marsilya': 'Marsilya' },
  'kl-kvara': { 'lokomotiv': 'Lokomotiv Moskova', 'dinamo batumi': 'Dinamo Batum' },
  'kl-tadic': { 'nec': 'NEC Nijmegen', 'al vahda': 'Al-Wahda' },
  'kl-mane': { 'el nasr': 'Al-Nassr' },
  'kl-kante': { 'al ittihad': 'Al-Ittihad', 'lester': 'Leicester City', 'inter': null },
  // başka birinin / başka kulübün tam adı bu sorudaki benzerine sayılmasın
  'trcup': { '1461 trabzon': null, 'trabzonspor': 'Trabzonspor' },
  'villa': { 'york city': null, 'new york city': 'New York City' },
  'kr-zlatan': { 'paris fc': null, 'juventus stadium': null, 'psg': 'PSG' },
  'dk-penkac': { 'frank de boer': null, 'ronald de boer': 'Ronald de Boer' },
  'trcoach': { 'papara park': null },
  // hocalar, bonservissizler, kiralıklar
  'hc-nap': { 'sari': 'Maurizio Sarri', 'konte': 'Antonio Conte', 'mourinho': null },
  'hc-new': { 'hau': 'Eddie Howe', 'şirer': 'Alan Shearer', 'kigan': 'Kevin Keegan' },
  'hc-isp': { 'luis suarez': 'Luis Suárez', 'luis enrike': 'Luis Enrique', 'guardiola': null },
  'hf-ferguson': { 'giks': 'Ryan Giggs', 'solksjer': 'Ole Gunnar Solskjær', 'fernando torres': null },
  'bd-psg': { 'mesi': 'Lionel Messi', 'neymar': null },
  'kg-27': { 'gerd müller': 'Gerd Müller', 'thomas müller': 'Thomas Müller', 'kimmich': null },
  'finalstad': { 'johan cruyff stadyumu': 'Johan Cruyff Arena' },
};
let n = 0; const hata = [];
for (const [id, l] of Object.entries(DENEME)) {
  const q = BANK.find(x => x.id === id);
  if (!q) { hata.push(`${id}: soru bankada yok`); continue; }
  for (const [yazi, bek] of Object.entries(l)) {
    const r = resolve(q, yazi), son = r.multi ? '?' : r.i >= 0 ? canon(q.a[r.i]) : null; n++;
    if (son !== bek) hata.push(`${id} "${yazi}" → ${son ?? 'kabul edilmedi'} (beklenen: ${bek ?? 'kabul edilmemeli'})`);
  }
}
for (const h of hata) console.log('✗', h);
console.log(hata.length ? `${hata.length} hata` : `${n} yazılış doğru eşleşti`);
process.exit(hata.length ? 1 : 0);

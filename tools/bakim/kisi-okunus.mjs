// Zor yazılan futbolcu ve hoca adlarının okunduğu gibi yazılışlarını bankadaki her soruya takma ad olarak ekler (ikinci kez çalışınca bir şey değişmez).
//   node tools/bakim/kisi-okunus.mjs
import fs from 'node:fs';
import { bankaOku, bankaYaz } from '../bank/lib/banka.mjs';
import { norm } from '../bank/lib/tr.mjs';
const yol = new URL('../../index.html', import.meta.url), s = fs.readFileSync(yol, 'utf8'), B = bankaOku(s);
const EK_ = {
  'Maurizio Sarri': 'sari', 'Ronald Koeman': 'kuman|kuuman', 'Eddie Howe': 'hau|edi hau', 'Kevin Keegan': 'kigan|kiigan', 'Steve Bruce': 'stiv brus|brus', 'Alan Pardew': 'pardü|pardiv|pardyu',
  'Sam Allardyce': 'alardays|sem alardays', 'Matthias Jaissle': 'jaysle|yaysle|jaisle', 'Guus Hiddink': 'hidink|hiding|gus hidink', 'Lucien Favre': 'favr|favre|lüsyen favr', 'John Heitinga': 'haytinga|heytinga',
  'Graeme Souness': 'sunes|gram sunes', 'Míchel': 'mişel|miçel', 'Wanderley Luxemburgo': 'luksemburgo|lüksemburgo', 'Vanderlei Luxemburgo': 'luksemburgo|lüksemburgo', 'Luis Enrique': 'enrike|luis enrike', 'Fernando Hierro': 'yero|iyero', 'José Antonio Camacho': 'kamaço',
  'Jérémy Ménez': 'mene|menes', 'El Hadji Diouf': 'diuf|el haci diyuf|el haci diuf', 'Aliou Cissé': 'sise|aliu sise', 'Djibril Cissé': 'sise|cibril sise', 'Édouard Cissé': 'sise', 'Noussair Mazraoui': 'mazravi|mazraui', 'Romain Saïss': 'sais|roman sais',
  'Mario Mandžukić': 'manjukiç|mancukiç|manzukiç', 'Ole Gunnar Solskjær': 'solksjer|solşer|solskyer|solsker', 'Ryan Giggs': 'giks|rayan giks', 'Wout Weghorst': 'vegorst|veghorst', 'Rachid Ghezzal': 'gezal|raşid gezal', 'Karl-Heinz Rummenigge': 'rumenige|rumenigge',
  'Jürgen Kohler': 'koler|yurgen koler', 'Stéphane Chapuisat': 'şapuizat|şapuiza', 'Dominik Szoboszlai': 'sobozlai|soboslay|zoboslay', 'Alan Shearer': 'şirer|şiyerer', 'Jupp Heynckes': 'haynkes|yup haynkes', 'Thomas Tuchel': 'tuhel|tuşel', 'Rafael Benítez': 'rafa benitez',
  'Thierry Henry': 'anri|tiyeri anri|henri', 'Javier Mascherano': 'maskerano|maşerano', 'Wayne Rooney': 'runi|veyn runi', 'Peter Schmeichel': 'şmayhel|şımayhel|smayhel', 'Kasper Schmeichel': 'şmayhel|smayhel', 'Bastian Schweinsteiger': 'şvaynştayger|şvaynstayger|svaynstayger',
  'Emmanuel Eboué': 'ebue', 'Patrice Évra': 'evra', 'Mesut Özil': 'ozil', 'Dirk Kuyt': 'kuyt|kayt|dirk kayt', 'Wesley Sneijder': 'snayder|sinayder|şnayder', 'Ruud van Nistelrooy': 'van nistelroy|nistelroy|fan nistelroy', 'Wojciech Szczęsny': 'şezni|çezni|şızesni|sezni',
  'Jakub Błaszczykowski': 'kuba|blaşikovski|blaşçikovski', 'Łukasz Piszczek': 'pişek|pişçek', 'Kevin Großkreutz': 'groskroyts|groskroyz', 'Lukas Podolski': 'podolski|poldi', 'Leroy Sané': 'sane|leroy sane', 'Michael Laudrup': 'laudrup', 'César Azpilicueta': 'azpilikueta|aspilikueta',
  'Cesc Fàbregas': 'fabregas|sesk fabregas', 'Virgil van Dijk': 'van dayk|fan dayk|van dik', 'Xherdan Shaqiri': 'şakiri|çakiri', 'Joe Cole': 'jo kol', 'Ashley Cole': 'eşli kol', 'Christian Eriksen': 'eriksen', 'Matthijs de Ligt': 'de liht|de ligt', 'Rasmus Højlund': 'hoylund|höylund',
  'Kylian Mbappé': 'embape|mbape', 'Pierre-Emerick Aubameyang': 'obameyang|aubameyang|abumeyang', 'Dimitri Payet': 'paye', 'Franck Ribéry': 'riberi|ribery', 'Gaël Clichy': 'klişi|klisi', 'William Gallas': 'galas', 'Florent Malouda': 'maluda', 'Claude Makélélé': 'makalele|makelele',
  'Zinédine Zidane': 'zidan|zizu', 'Eiður Guðjohnsen': 'gudyonsen|gudjonsen|gudconsen', 'Freddie Ljungberg': 'lyungberg|yungberg|liyungberg', 'Fredrik Ljungberg': 'lyungberg|yungberg|liyungberg', 'Jimmy Floyd Hasselbaink': 'haselbaynk|haselbank', 'Theo Walcott': 'volkot|valkot',
  'Thibaut Courtois': 'kurtua|kurtuva', 'Kevin De Bruyne': 'de brüyne|de bruyne|de broyne|debruyne', 'Ivan Rakitić': 'rakitiç', 'Joško Gvardiol': 'gvardiyol|guvardiol', 'Emmanuel Adebayor': 'adebayor|adebayır', 'Kenny Dalglish': 'dalgliş', 'Uli Hoeneß': 'hönes|hones', 'Dieter Hoeneß': 'hönes',
};
const EK = Object.fromEntries(Object.entries(EK_).map(([k, v]) => [norm(k), v]));
let n = 0;
for (const q of B) {
  const var_ = new Set(q.a.flatMap(a => a.split('|').map(norm)));
  // aynı soruda aynı okunuşu taşıyan iki kişi varsa (Schmeichel'ler, Hoeneß'ler) hiçbirine eklenmez
  const say = {}; for (const a of q.a) for (const x of new Set((EK[norm(a.split('|')[0])] || '').split('|').map(norm))) if (x) say[x] = (say[x] || 0) + 1;
  q.a = q.a.map(a => {
    const g = new Set(), ek = (EK[norm(a.split('|')[0])] || '').split('|').filter(x => x && !var_.has(norm(x)) && say[norm(x)] === 1 && !g.has(norm(x)) && g.add(norm(x)));
    n += ek.length; return [a, ...ek].join('|');
  });
}
fs.writeFileSync(yol, bankaYaz(s, B)); console.log(`${n} takma ad eklendi`);

#!/usr/bin/env node
// Sesletimle yazılan adları ("çeko", "ziko", "şumaher") bankadaki bütün sorulara takma ad olarak ekler.
//   node sesletim.mjs          → ../../index.html'i günceller (tekrar çalıştırmak zararsız)
// Aynı soruda başka bir cevapla çakışan takma ad eklenmez.
import fs from 'node:fs';
import path from 'node:path';
import { bankaOku, bankaYaz } from './lib/banka.mjs';
import { norm } from './lib/tr.mjs';

const SES = {
  'Edin Džeko': 'çeko', 'Zico': 'ziko', 'Harald Schumacher': 'şumaher', 'José Mourinho': 'murinyo|morinyo', 'Pierre van Hooijdonk': 'hoydonk|van hoydonk',
  'Sebastian Szymański': 'şimanski|simanski', 'Mattéo Guendouzi': 'genduzi|guenduzi', 'Elvir Baljić': 'baliç|baliş', 'Mateja Kežman': 'kejman', 'Dirk Kuyt': 'kayt|köyt',
  'Joachim Löw': 'löv', 'Michy Batshuayi': 'batşuayi|batsuayi', 'Mauro Icardi': 'ikardi', 'Victor Osimhen': 'osimen', 'Wesley Sneijder': 'snayder|şnayder',
  'Ricardo Quaresma': 'kuaresma', 'Milan Škriniar': 'şkriniar', 'Martin Škrtel': 'şkırtel|skirtel', 'Gheorghe Hagi': 'haci|haçi',
  'Zinedine Zidane': 'zidan', 'Thierry Henry': 'henri', 'Johan Cruyff': 'kruyf|cruyf', 'Mircea Lucescu': 'luçesku', 'Jupp Derwall': 'derval',
  // Dünya Kupası / Euro yıldızları
  'Antoine Griezmann': 'grizman|griezman', 'Olivier Giroud': 'jiru|jirud', 'Didier Deschamps': 'deşam|deşamp', 'Marcel Desailly': 'desayi', 'David Trezeguet': 'trezege',
  'Patrick Vieira': 'viera', 'Lilian Thuram': 'turam', 'Fabien Barthez': 'bartez', 'Youri Djorkaeff': 'corkaef|jorkaef', 'Robert Pirès': 'pires', 'Aurélien Tchouaméni': 'çuameni', 'Kylian Mbappé': 'embape|mbape',
  'Iker Casillas': 'kasiyas|kasiyyas', 'Gerard Piqué': 'pike', 'Sergio Busquets': 'buskets', 'Xavi': 'çavi|şavi', 'Dani Carvajal': 'karvahal|karvayal', 'Marc Cucurella': 'kukureya|kukurella', 'Mikel Oyarzabal': 'oyarsabal',
  'Giorgio Chiellini': 'kiellini|kiyellini', 'Federico Chiesa': 'kieza|kiyeza', 'Gianluigi Donnarumma': 'donaruma', 'Roberto Baggio': 'bacio|bacco',
  'Oliver Kahn': 'kan', 'Jürgen Klinsmann': 'klinsman', 'Michael Ballack': 'balak', 'Lothar Matthäus': 'mateus|matheus', 'Franz Beckenbauer': 'bekenbauer', 'Bastian Schweinsteiger': 'şvaynştayger|şvaynstayger', 'Peter Schmeichel': 'şmaykel|şmeykel',
  'Alan Shearer': 'şirer|şiirer', 'Wayne Rooney': 'runi|ruuni', 'Paul Scholes': 'skols', 'Steven Gerrard': 'cerrard|cerard', 'David Beckham': 'bekam|bekham', 'Jude Bellingham': 'belingam|belingham',
  'Patrik Schick': 'şik|şikk', 'Xherdan Shaqiri': 'şakiri', 'Hristo Stoichkov': 'stoyçkov|stoiçkov', 'Wojciech Szczęsny': 'şezni|şçesni|çezni|sezni', 'Georginio Wijnaldum': 'vaynaldum|vijnaldum', 'Andriy Shevchenko': 'şevçenko',
  'Gonzalo Higuaín': 'iguain|igvain|higuayin', 'Garrincha': 'garinça', 'Cafu': 'kafu', 'Thibaut Courtois': 'kurtua|kortua', 'Kevin De Bruyne': 'de bruyn|de brüyne', 'Thiago Silva': 'tiyago silva|tiago silva', 'Denis Cheryshev': 'çerişev',
  'Yassine Bounou': 'bono|bunu', 'Carlos Queiroz': 'keyroz|kueyroz', 'Phillip Cocu': 'koku', 'Erling Haaland': 'haland|halant', 'Michael Owen': 'ovın|oven', 'Raheem Sterling': 'störling', 'Sérgio Conceição': 'konseysao|konseisao',
};
const file = path.resolve(import.meta.dirname, '../../index.html');
const src = fs.readFileSync(file, 'utf8'), bank = bankaOku(src);
const ses = new Map(Object.entries(SES).map(([k, v]) => [norm(k), v.split('|')]));
let n = 0;
for (const p of bank) {
  const sahip = new Map();
  p.a.forEach((a, i) => { for (const x of a.split('|')) { sahip.set(norm(x), i); for (const w of x.split(' ')) if (!sahip.has(norm(w))) sahip.set(norm(w), i); } });
  p.a.forEach((a, i) => {
    const var_ = new Set(a.split('|').map(norm));   // takma ad başka cevabın adında geçiyorsa ekleme; kendi adının parçasıysa ekle
    const yeni = a.split('|').flatMap(x => ses.get(norm(x)) || []).filter(x => !var_.has(norm(x)) && (sahip.get(norm(x)) ?? i) === i);
    if (yeni.length) { p.a[i] = [a, ...yeni].join('|'); n += yeni.length; for (const x of yeni) sahip.set(norm(x), i); }
  });
}
fs.writeFileSync(file, bankaYaz(src, bank));
console.log(`${n} takma ad eklendi`);

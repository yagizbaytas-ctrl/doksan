// Eski "tüm zamanlar" listelerinin eksikleri: sezon/transfer verisinde hiç olmayan efsaneler ve 2026 transferleri.
//   node tools/bakim/tamir2.mjs      (iki kez çalıştırmak zararsız: var olan ad yeniden eklenmez)
import fs from 'fs';
const F=new URL('../../index.html',import.meta.url),h=fs.readFileSync(F,'utf8'),RE=/(<script id="bankData" type="application\/json">)([\s\S]*?)(<\/script>)/;
const B=JSON.parse(h.match(RE)[2]),G=Object.fromEntries(B.map(p=>[p.id,p]));
const TAK={};for(const p of B)for(const x of p.a){const c=x.split('|')[0];if(x.length>(TAK[c]||'').length)TAK[c]=x}   // bankadaki en geniş takma ad dizisi
const E={
'mv-cl20':'Patrick Kluivert=60',
'lg-4':'Patrick Kluivert=52;Anthony Réveillère|Reveillere=88;Maniche=78;Juan Pablo Sorín|Sorin=84;Christophe Dugarry|Dugarry=80;Abel Xavier=82;Ibrahima Bakayoko|Bakayoko=95',
'lg-3gol':'Patrick Kluivert=46;Savo Milošević|Milosevic=78;Darko Kovačević|Kovacevic=80;Florin Răducioiu|Raducioiu=88;Stefan Schwarz|Schwarz=93;Darío Silva|Dario Silva=86;Ibrahima Bakayoko|Bakayoko=95',
'lg-pl4':'Boudewijn Zenden|Zenden|Bolo Zenden=80;Nick Barmby|Barmby=84;Luke Young=90;Titus Bramble|Bramble=88;Kevin Kilbane|Kilbane=86;Lee Bowyer|Bowyer=82;Marcus Bent=88;Don Hutchison|Hutchison=92;Darren Huckerby|Huckerby=92',
'lg-tr5':'Emre Aşık=70;Uğur Boral=74;Elvir Bolić|Bolic|Elvir Boliç=66;Sergen Yalçın|Sergen=34;Elvir Baljić|Baljic|Elvir Baliç=62;Ersen Martin=72;Engin Baytar=80;Yusuf Şimşek=78',
'by-uzun':'Jan Koller|Koller=20;Zeljko Kalac|Željko Kalac|Kalac=82;Kristof Van Hout|Van Hout=90;Tor Hogne Aarøy|Aaroy=95;Simon Makienok|Makienok=92;Goran Blažević|Blazevic=96;Henk Veerman|Veerman=94;Lucas Bergström|Bergstrom=90;Mikkel Qvist|Qvist=98;Simon Bloch Jørgensen|Bloch Jorgensen=97;Demba Thiam=97;Abdoul Ba=97;Alexei Koșelev|Koselev|Alexei Koselev=97;Matt Macey|Macey=96;Burak Bozan=94;Florian Wiegele|Wiegele=98;Till Cissokho=98;Andreas Linde|Linde=97;Tim Bakens|Bakens=99;Jurgen Wevers|Wevers=99',
'by-kisa':'Diego Maradona|Maradona=8;Romário|Romario=40;Gianfranco Zola|Zola=36;Thomas Häßler|Hassler|Haessler|Häßler|Thomas Hassler=66;Alain Giresse|Giresse=78;Rui Barros=88;Allan Simonsen|Simonsen=82;Jimmy Johnstone|Johnstone=84;Billy Bremner|Bremner=84;Juninho Paulista=68;Bernard=62;Alanzinho=48;Arthur Boka|Boka=82;Ikechi Anya|Anya=90;Thulani Serero|Serero=90;Christian Atsu|Atsu=68;Giannis Fetfatzidis|Fetfatzidis=90;Andrés Cubas|Cubas=92;Tijani Babangida|Babangida=88;Rui Borges=96;Salvador Agra=95;Élton|Elton=94;Othmane Boussaid|Boussaid=96;Benjamin Bouchouari|Bouchouari=88;Mohammed Abu Fani|Abu Fani=88;Vasil Kušej|Kusej=95;Darwin Quintero|Quintero=93',
'tr-bar':'Marc Overmars|Overmars=58;Anthony Gordon|Gordon=42',
'tr-mci':'Antoine Semenyo|Semenyo=40','tr-liv':'Jérémy Jacquet|Jacquet=72','tr-ars':'Piero Hincapié|Hincapie|Hincapié=58;Riccardo Calafiori|Calafiori=60','tr-juv':'Loïs Openda|Openda=58','tr-atm':'Ademola Lookman|Lookman=48',
'tr-defans':'Jérémy Jacquet|Jacquet=74','tr-kaleci':'Sébastien Frey|Frey=80',
'tm-al7-141':'Wesley Sneijder|Sneijder|Snayder|Şnayder=22;Mário Jardel|Jardel|Mario Jardel=40;Mbaye Diagne|Diagne=44;Zvjezdan Misimović|Misimovic=66;Abdul Kader Keïta|Keita|Kader Keita=60;Elano=58;Burak Yılmaz=36',
'tm-al7-36':'Dani Güiza|Guiza|Güiza|Daniel Güiza=36;Nicolas Anelka|Anelka=42;Moussa Sow|Sow=38;Emmanuel Emenike|Emenike=46;Raul Meireles|Meireles=50;Mateja Kežman|Kezman|Mateja Kezman=52;Mamadou Niang|Niang=54;Stephen Appiah|Appiah=55;Diego Lugano|Lugano=56;Giuliano|Giuliano de Paula=62;Mehmet Topuz|Topuz=64;Alper Potuk=72;Cristian Baroni|Cristian=72;Miloš Krasić|Krasic|Milos Krasic=74',
'tm-al7-114':'Ricardo Quaresma|Quaresma=22;Rodrigo Tabata|Tabata=66',
'tm-sat15':'Elvir Baljić|Baljic|Elvir Baliç=44;Jay-Jay Okocha|Okocha=46;Moussa Sow|Sow=58',
'ta-25557-418':'Klaas-Jan Huntelaar|Huntelaar=68;Antonio Cassano|Cassano=76'};
let n=0;
// bozuk takma adlar (Wikidata'daki şakalar) ve yanlış yazılmış bir ad
for(const p of B)p.a=p.a.map(x=>x.replace(/\|(Umut burugudut bulut|Ibrahim karimov)(?=\||$)/g,'').replace(/^Burhan Sargın$/,'Burhan Sargun|Burhan Sargın'));
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ı/g,'i').replace(/ø/g,'o');
for(const[id,v]of Object.entries(E)){const p=G[id];if(!p){console.log('YOK',id);continue}
 const var_=new Set(p.a.map(x=>nrm(x.split('|')[0])));
 for(const x of v.split(';')){const[ad,r]=x.split('='),c=ad.split('|')[0];if(var_.has(nrm(c)))continue;
  const es=Object.keys(TAK).find(k=>nrm(k)===nrm(c)),t=es?[...new Set([...TAK[es].split('|'),...ad.split('|').slice(1)])]:ad.split('|');p.a.push(t.join('|'));p.r.push(+r);var_.add(nrm(c));n++}
 const s=p.a.map((a,i)=>[a,p.r[i]]).sort((a,b)=>a[1]-b[1]);p.a=s.map(x=>x[0]);p.r=s.map(x=>x[1])}
for(const p of B)if(/^(tr-|tm-sat15$)/.test(p.id))p.n=p.n.replace('2025 sonuna kadar','2026 yazına kadar');
for(const i of['tm-al7-141','tm-al7-36','tm-al7-114'])G[i].n='Tüm zamanlar · 2026 yazına kadar';
fs.writeFileSync(F,h.replace(RE,(_,a,b,c)=>a+JSON.stringify(B)+c));console.log(n,'cevap eklendi ·',B.length,'soru');

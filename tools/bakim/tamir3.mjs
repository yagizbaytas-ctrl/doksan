// 2026 yazı transferleri + hatalı kulüp kayıtları: eski kulüp sorularına ekler ve siler.
//   node tools/bakim/tamir3.mjs      (iki kez çalıştırmak zararsız)
import fs from 'fs';
const F=new URL('../../index.html',import.meta.url),h=fs.readFileSync(F,'utf8'),RE=/(<script id="bankData" type="application\/json">)([\s\S]*?)(<\/script>)/;
const B=JSON.parse(h.match(RE)[2]),G=Object.fromEntries(B.map(p=>[p.id,p]));
const TAK={};for(const p of B)for(const x of p.a){const c=x.split('|')[0];if(x.length>(TAK[c]||'').length)TAK[c]=x}
// Eklenenler: Wikidata kulüp kayıtları (başlangıcı 2026) + kulüp duyuruları
const E={
'tm-ku-141-por':'Rafael Leão|Leao=14',
'tm-ku-141-fra':'El Chadaille Bitshiabu|Bitshiabu=48;Lesley Ugochukwu|Ugochukwu=46',
'tm-ku-114-ger':'Alexander Nübel|Nubel|Nuebel=28',
'eu-ku-281-arg':'Gerónimo Rulli|Rulli=62',
'eu-ku-31-spa':'Víctor Muñoz=54',
'eu-ku-631-fra':'Maxence Lacroix|Lacroix=50',
'eu-ku-631-spa':'Pep Chavarría|Chavarria=66',
'eu-ku-13-arg':'Cristian Romero|Cuti Romero|Romero|Cuti=26',
'eu-ku-368-fra':'Youssouf Fofana=48',
'eu-ku-15-spa':'Miguel Gutiérrez=54',
'eu-kk-631-5':'Diego Moreira=74;Omari Hutchinson|Hutchinson=64',
'eu-kk-631-6195':'Benoît Badiashile|Badiashile=54',
'eu-kk-11-16':'Ethan Nwaneri|Nwaneri=36',
'eu-kk-148-13':'Cristian Romero|Cuti Romero|Romero|Cuti=16',
'eu-kk-148-506':'Guglielmo Vicario|Vicario=30;Pape Matar Sarr|Pape Sarr|Sarr=36',
'eu-kk-13-1049':'Lee Kang-in|Kang-in Lee|Kangin Lee|Lee=24',
'eu-kk-368-5':'Youssouf Fofana=42',
'eu-kk-506-12':'Zeki Çelik=30',
'eu-kk-46-398':'Davide Frattesi|Frattesi=36;Andrea Pinamonti|Pinamonti=60',
'eu-tk-141-631':'Lesley Ugochukwu|Ugochukwu=58',
'eu-tk-36-631':'Nathan Aké|Ake=42',
'eu-tk-114-11':'Leandro Trossard|Trossard=14',
'eu-tk-114-16':'Salih Özcan=28',
'eu-kk-31-418':'Víctor Muñoz=64',
'eu-kk-418-46':'Denzel Dumfries|Dumfries=34',
'tm-sl50m':'Mohamed Salah|Salah|Mo Salah=20;Romelu Lukaku|Lukaku=26;Rafael Leão|Leao=28;Dušan Vlahović|Vlahovic=36;Fabinho=46;Mason Greenwood|Greenwood=44',
'slcl':'Fabinho=34',
'lu-TR1-eng':'Mason Greenwood|Greenwood=16',
'lu-TR1-ita':'Fabio Miretti|Miretti=38',
'lu-IT1-pol':'Kamil Grabara|Grabara=56',
'fbd-ll':'Mason Greenwood|Greenwood=30'};
// Silinenler: altyapı/B takımı, hocalık, savaş yılı konukluğu, aynı adlı kulüp ya da uydurma kayıt
const S={
'tm-ku-36-ger':'Alper Balaban','eu-ku-131-bra':'Severino Vasconcelos','eu-ku-506-bra':'Ricardo Xavier','eu-ku-46-arg':'Pedro Manfredini','eu-ku-46-bra':'Gilmar Rinaldi','eu-ku-12-bra':'Buru',
'eu-ku-27-fra':'Saër Sène','eu-ku-15-fra':'Romuald Peiser','eu-ku-15-tür':'Erkan Öztürk;Ersin Demir','eu-ku-11-spa':'Fabián Caballero','milaninter':'Romeo Benetti','eu-kk-985-11':'Alex Forsyth;Bobby Beale',
'eu-kk-281-31':'Arthur Goddard;John Gidman;Alf Hanson','eu-kk-281-631':'Alf Hanson','eu-kk-281-11':'Billy Blyth;John Ryan','eu-kk-631-11':'Joe Bradshaw','eu-kk-631-16':'Jimmy Greaves','eu-kk-11-15':'Stefan Schwarz',
'eu-kk-418-13':'Javi Guerrero','eu-kk-418-27':'Dinu Sănmărtean','eu-kk-131-13':'Tomás Reñones','eu-kk-131-12':'Zoltán Czibor','eu-kk-131-27':'Udo Lattek','eu-kk-131-16':'Mohamed Zidan;Udo Lattek',
'eu-kk-506-5':'Romeo Menti;Virginio De Paoli;Luigi Pasetti','eu-kk-506-46':'Romeo Benetti;Giampaolo Menichelli','eu-kk-506-12':'Paolo Giovannelli;Sergio Petrelli','eu-kk-506-398':'Sergio Petrelli',
'eu-kk-5-6195':'Nello Di Costanzo;Gianni De Rosa','eu-kk-46-12':'Benny Carbone;Romeo Benetti;Pedro Manfredini;Giampaolo Menichelli','eu-kk-46-398':'Maino Neri','eu-kk-6195-12':'Benny Carbone',
'eu-kk-27-16':'Udo Lattek;Mohammed Gargo','eu-kk-27-15':'Udo Lattek','eu-kk-16-15':'Udo Lattek','eu-kk-15-583':'Romuald Peiser'};
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ı/g,'i').replace(/ø/g,'o');
let n=0,s=0;
for(const[id,v]of Object.entries(S)){const p=G[id];if(!p){console.log('YOK',id);continue}
 for(const ad of v.split(';')){const i=p.a.findIndex(x=>nrm(x.split('|')[0])===nrm(ad));if(i<0)continue;p.a.splice(i,1);p.r.splice(i,1);s++}}
for(const[id,v]of Object.entries(E)){const p=G[id];if(!p){console.log('YOK',id);continue}
 const var_=new Set(p.a.map(x=>nrm(x.split('|')[0])));
 for(const x of v.split(';')){const[ad,r]=x.split('='),c=ad.split('|')[0];if(var_.has(nrm(c)))continue;
  const es=Object.keys(TAK).find(k=>nrm(k)===nrm(c)),t=es?[...new Set([...TAK[es].split('|'),...ad.split('|').slice(1)])]:ad.split('|');p.a.push(t.join('|'));p.r.push(+r);var_.add(nrm(c));n++;if(process.argv.includes('--yaz'))console.log(id,t.join('|'),r)}
 const y=p.a.map((a,i)=>[a,p.r[i]]).sort((a,b)=>a[1]-b[1]);p.a=y.map(x=>x[0]);p.r=y.map(x=>x[1])}
fs.writeFileSync(F,h.replace(RE,(_,a,b,c)=>a+JSON.stringify(B)+c));console.log(n,'cevap eklendi ·',s,'cevap silindi ·',B.length,'soru');

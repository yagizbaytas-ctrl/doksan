// Doğruluk kontrolü 1 (Aralık 2026): kaynakla karşılaştırmada çıkan yanlış cevapları siler, eksik ve eskimiş cevapları ekler.
//   node tools/bakim/dogruluk1.mjs      (iki kez çalıştırmak zararsız)
import fs from 'fs';
const F=new URL('../../index.html',import.meta.url),h=fs.readFileSync(F,'utf8'),RE=/(<script id="bankData" type="application\/json">)([\s\S]*?)(<\/script>)/;
const B=JSON.parse(h.match(RE)[2]),G=Object.fromEntries(B.map(p=>[p.id,p]));
const TAK={};for(const p of B)for(const x of p.a){const c=x.split('|')[0];if(x.length>(TAK[c]||'').length)TAK[c]=x}
// Silinenler: kadroda olmayan ya da o kulüpte hiç oynamamış oyuncular
const S={
'kd-tr-2002':'Ogün Temizkanoğlu',            // 23 kişilik kadroda yok (jfjelstul/worldcup)
'tr2008squad':'Gökhan Gönül',                // sakatlandı, kadroda yok
'sloyhoca':'Fatih Terim',                    // oyuncuyken lig şampiyonluğu yok
'eredivisie':'Rapid JC',                     // 1955–56: Eredivisie 1956'da kuruldu
'eu-kk-985-11':'Mason Greenwood','eu-kk-985-583':'Mason Greenwood;Tahith Chong',
'eu-kk-131-13':'Peru Nolaskoain','eu-kk-131-368':'Peru Nolaskoain','eu-kk-13-368':'Peru Nolaskoain;Javi Montero',
'eu-kk-131-1049':'Hugo Duro','ek-131':'Hugo Duro;Ander Barrenetxea',
'eu-kk-281-631':'Claudio Gomes','eu-ku-631-fra':'Claudio Gomes',
'eu-kk-631-11':'Joe Willock','ek-631':'Joe Willock',
'eu-tk-114-368':'Javi Montero'};
// Eklenenler: ad|takma ad = bilinirlik puanı
const E={
'kd-tr-2002':'Abdullah Ercan=60',
'sloyhoca':'Hamza Hamzaoğlu|Hamza=48;Ertuğrul Sağlam=62',
'treng':'Emre Belözoğlu=12;Tugay Kerimoğlu=30;Cengiz Ünder=32;Yıldıray Baştürk=45;Enes Ünal=48;Okay Yokuşlu=55;Gökhan Töre=60;Hakan Ünsal=70;Kerim Frei=80;Jem Karacan|Cem Karacan=88;Bülent Akın=96',
'tritaly':'Ümit Davala=45;Salih Uçan=62;Şükrü Gülesin|Gülesin=82;Bülent Eken=92;Bülent Esel=97',
'tr2024squad':'Yusuf Yazıcı=55;Ahmetcan Kaplan=92',
'gre04':'Georgios Georgiadis|Georgiadis=86;Theofanis Katergiannakis|Fanis Katergiannakis|Katergiannakis=99',
'trcup':'Akhisarspor|Akhisar|Akhisar Belediyespor=72',
'ucl2club':'Gerard Piqué=20;David Alaba=32;Achraf Hakimi=33;Deco=44;Edwin van der Sar=46;Antonio Rüdiger=40;Thiago Alcántara=50;Thiago Motta=60;Lucas Hernández=57;Fernando Redondo=72;Xherdan Shaqiri=64;Kepa Arrizabalaga=70;Daniel Sturridge=74;José Bosingwa=82;Paulo Ferreira=88;Scott Carson=94',
'realtr':"Samuel Eto'o=30;Hamit Altıntop=40;Roberto Soldado=60;Álvaro Negredo=60;Elvir Baljić=66;Geremi=68;Royston Drenthe=76;Flávio Conceição=80;Cicinho=84;Julien Faubert=88",
'gscoach':'Reiner Hollmann|Hollmann=60;Reinhard Saftig|Saftig=70;Sigi Held|Siegfried Held|Held=74;Tomislav Ivić|Ivic=82;Brian Birch|Birch=86;Malcolm Allison|Allison=90;Don Howe|Howe=95',
'bjkcoach':'Nevio Scala|Scala=62;Karl-Heinz Feldkamp=64;Hans-Peter Briegel|Briegel=66;Branko Stanković|Stankovic=80;Miloš Milutinović|Milutinovic=86;Đorđe Milić|Djordje Milic|Milic=92',
'istanbul':'Feriköy|Ferikoy=88;Beyoğluspor|Beyoglu=94;Yeşildirek|Yesildirek=97',
'bdocoach':'Allan Simonsen=90',
'babaogul':'Blind=60;Thiago|Thiago Alcántara=50',
'dkhattrick':'Harry Andersson=98',
'wcsl':'Juan Mata=30',
'bjkpt':'Gedson Fernandes|Gedson=45',
'kr-dzeko':'Ústí nad Labem|Usti nad Labem|Usti=92',
'mertens':'Eendracht Aalst|Aalst=96',
'kr-rcarlos':'Atlético Mineiro=80',
'kr-alexis':'CF Montréal|Montreal|Montreal Impact=75',
'kr-balotelli':'Al-Ittifaq|Al Ittifaq|İttifak=85',
'mancini':'Al-Sadd=92',
'turkiyeyegol':'Nestory Irankunda|Irankunda=67;Sebastian Berhalter|Berhalter=76;Connor Metcalfe|Metcalfe=82;Matías Galarza|Galarza=84;Auston Trusty|Trusty=86',
'rk-cl4':"Samuel Eto'o=30",
'rk-pl400':'Kevin Davies=80',
'ck-big6':'Peter Beardsley=54',
'sm-tr-b5':'Federico Giunti|Giunti=66',
'ct-bar':'Dani García=74;Ludovic Sylvestre|Sylvestre=86',
'ct-mil':'Nnamdi Oduamadi|Oduamadi=88',
'ct-liv':'Charles Itandje|Itandje=66;Jean-Michel Ferri|Ferri=90',
'ct-che':'Gaël Kakuta|Kakuta=60;Dave Mitchell=94',
'kd-liv-14':'Jordon Ibe|Ibe=78;Andre Wisdom|Wisdom=88;Brad Smith=94;João Carlos Teixeira|Teixeira=96',
'kr-coutinho':'Santos=60','kr-james':'Atlético Nacional=70','kr-morata':'Leganés=78',
'kr-aubameyang':'Deportivo La Coruña=64','kr-batshuayi':'Abha=88','kr-nani':'Aktobe|Aktöbe=90'};
// Not değişiklikleri
const N={'turkiyeyegol':'1996–2026 turnuvaları · kendi kalesine goller hariç','kr-nani':"altyapı hariç · 2026'ya kadar"};
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ı/g,'i').replace(/ø/g,'o').replace(/đ/g,'d');
let n=0,s=0;
for(const[id,v]of Object.entries(S)){const p=G[id];if(!p){console.log('YOK',id);continue}
 for(const ad of v.split(';')){const i=p.a.findIndex(x=>nrm(x.split('|')[0])===nrm(ad));if(i<0)continue;p.a.splice(i,1);if(p.r)p.r.splice(i,1);s++}}
for(const[id,v]of Object.entries(E)){const p=G[id];if(!p){console.log('YOK',id);continue}
 const var_=new Set(p.a.map(x=>nrm(x.split('|')[0])));
 for(const x of v.split(';')){const[ad,r]=x.split('='),c=ad.split('|')[0];if(var_.has(nrm(c)))continue;
  const es=Object.keys(TAK).find(k=>nrm(k)===nrm(c)),t=(es?[...new Set([...TAK[es].split('|'),...ad.split('|').slice(1)])]:ad.split('|')).join('|');
  if(p.r){const i=p.r.findIndex(y=>y>+r),j=i<0?p.r.length:i;p.a.splice(j,0,t);p.r.splice(j,0,+r)}
  else p.a.splice(Math.round(p.a.length*r/100),0,t);                       // puansız soruda sıra bilinirliği verir
  var_.add(nrm(c));n++;if(process.argv.includes('--yaz'))console.log(id,t,r)}}
for(const[id,v]of Object.entries(N))if(G[id])G[id].n=v;
fs.writeFileSync(F,h.replace(RE,(_,a,b,c)=>a+JSON.stringify(B)+c));console.log(n,'cevap eklendi ·',s,'cevap silindi ·',B.length,'soru');

// Doğruluk kontrolü 2 (Aralık 2026): 1000 sorunun kaynakla karşılaştırmasında çıkan yanlışlar, eksik cevaplar ve hatalı takma adlar.
//   node tools/bakim/dogruluk2.mjs      (iki kez çalıştırmak zararsız)
import fs from 'fs';
const F=new URL('../../index.html',import.meta.url),h=fs.readFileSync(F,'utf8'),RE=/(<script id="bankData" type="application\/json">)([\s\S]*?)(<\/script>)/;
const B=JSON.parse(h.match(RE)[2]),G=Object.fromEntries(B.map(p=>[p.id,p]));
const TAK={};for(const p of B)for(const x of p.a){const c=x.split('|')[0];if(x.length>(TAK[c]||'').length)TAK[c]=x}
// Silinenler
const S={
'dg-rio':'Catanha',                 // Recife doğumlu (Wikidata, Wikipedia)
'tm-al7-141':'Burak Yılmaz',        // 2012'deki bonservis 5 milyon € (Wikipedia)
'sm-pl-it':'Fikayo Tomori'};        // Chelsea'nin 2016–17 şampiyonluğunda lig maçı yok (Transfermarkt)
// Eklenenler: ad|takma ad = bilinirlik puanı ("!" = aynı adlı oyuncular var, bankadaki takma adları alma)
const E={
"ta-28003-131":"Carles Pérez=46",
"ta-8198-418":"Marcos Llorente=46;Theo Hernández=54;Jesús Vallejo=70;Achraf Hakimi=33;Mariano Díaz=93",
"ta-5023-506":"Wojciech Szczęsny=44;Marco Storari=52;Neto=74;Arthur Melo=42;Luca Marrone=80",
"ta-5958-12":"William Vainqueur=80;Seydou Doumbia=70;Ervin Zukanović=90;Thomas Vermaelen=44;Gerson=64;Iago Falque=40;Łukasz Skorupski=80;Daniele Verde=74;Víctor Ibarbo=80;Alessio Romagnoli=57",
"ta-25557-418":"Sergio Arribas=80;Jesús Vallejo=70;Achraf Hakimi=33",
"ta-3332-985":"Guillermo Varela=90",
"ta-26399-281":"Scott Sinclair=59;Nathan Aké=46;Eric García=78",
"ta-58088-141":"Steven Nzonzi=37;Peter Etebo=62;Tarık Çamdal=86;Juan Mata=40;Omar Elabdellaoui=80;Nigel de Jong=60;Erick Pulgar=70;Iasmin Latovlevici=68;Josué=44;Cédric Bakambu=74;Emre Mor=57;Cris=76;Derrick Köhn=98;Przemysław Frankowski=80;José Rodríguez=96;Marcelo Saracchi=80;Aytaç Kara=50;Fatih Öztürk=97;Angeliño=39;Yusuf Demir=52;Haris Seferović=72;Álvaro Morata=45;Blerim Džemaili=80;Izet Hajrović=78;Ozan Kabak=59;Kazımcan Karataş=92;Jimmy Durmaz=90;İsmail Jakobs=68;Aydın Yılmaz=88;Metehan Baltacı=90;Tanguy Ndombélé=48;Arda Turan=24;Adem Büyük=66;Gedson Fernandes=35;Şener Özbayraklı=66;Nicolò Zaniolo=59;Oğulcan Çağlayan=86;Milot Rashica=40;Okan Kocuk=90;Florin Andone=80;Emre Taşdemir=90;DeAndre Yedlin=56;Eyüp Aydın=97;Eren Elmalı=64;Carlos Vinícius=89;Olimpiu Moruțan=90;Alpaslan Öztürk=79;Michy Batshuayi=31;Muğdat Çelik=97;Fredrik Midtsjø=80;Ahmed Kutucu=81",
"ta-4188-114":"Nicolas Isimat-Mirin=90;Alexis Ruano=41;Enzo Roco=90;Shinji Kagawa=42",
"ta-8198-985":"Charlie McNeill=97",
"ta-126414-46":"Luka Topalović=90;Lucien Agoumé=48;Raffaele Di Gennaro=90;Matteo Cocchi=97;Matteo Lavelli=97;Mike Aidoo=97;Mattia Zanotti=80;Thomas Berenbruch=97",
"ta-861410-418":"Daniel Mesonero=97;Manuel Ángel=90;Álvaro Carrillo=97;César Palacios=80;Mario Martín=80;Manu Serrano=97;Jorge Cestero=80;Víctor Valdepeñas=97;Diego Aguado=97;Daniel Yáñez=97;Lorenzo Aguado=97;David Jiménez=90;Fran González=90",
"ta-197838-1003":"Khanya Leshabela=97;Woyo Coulibaly=90;Tom Lawrence=80;Odsonne Édouard=70;Gökhan İnler=69;Joseph Dodoo=97;Lewis Brunt=97;Ryan Bertrand=74;Ryan Bennett=80;Chris Wood=54;Matthew Upson=80;Anthony Knockaert=80;Jeremy Monga=97;Jakub Stolarczyk=97;Nick Powell=90;Mark Schwarzer=70;Eldin Jakupovic=97;Vontae Daley-Campbell=97;Bartosz Kapustka=80;Jake Evans=97;Sidnei Tavares=90;Molla Wagué=90;Will Alves=97;Michael Golding=90;George Hirst=80;Luis Hernández=76",
"ta-21369-13":"Abdelkader Oueslati=97;Josuha Guilavogui=80;Domingo Cisma=90;Jorge Pulido=90",
"ta-845654-506":"Nikola Sekulov=97;Joseph Nonge=90;Lorenzo Anghelè=97;Leonardo Cerri=97;Jonas Rouhi=90;Emil Holm=80;Tiago Djaló=68;Diego Pugno=97",
"by-uzun":"!Samuel Brolin=97;!Stefan Sapic=97;!Leonardo Rocha=97;!Jamie Lawrence=97;!Tom Ritzy Hülsmann=97;!Aleksandar Vulic=97",
"by-kisa":"!Matías Pisano=90;!Abdulrahman Ghareeb=90;!Jonathan Menéndez=90;!Clifford Aboagye=90;!Omar Fernández=90;!Benson Manuel=80;!Matheuzinho=90;!Lucas Rodríguez=90;!Gabi Kanichowsky=90;!Mehdi Ghayedi=90;!Nahuel Barrios=90;!Parfait Guiagon=90;!Diogo Nascimento=90;!Akinkunmi Amoo=90;!Marcelo Flores=90;!Lucas Vera=90;!Matías Segovia=90;!Ishaq Abdulrazak=90;!Santiago Montiel=90;!Newerton=80;!Lucas Ronier=80;!Santiago Sandoval=90;!Douglas Owusu=90",
"no-che9":"João Pedro=42;Mark Stein=97",
"eu-el-final":"Carlos Bacca|Bacca=50",
"kd-barca-26":"Xavi Espart=97",
"kd-psg-26":"Dro Fernández|Dro=90",
"kd-ajax-19":"Dani de Wit=85",
"kd-liverpool-05":"Chris Kirkland|Kirkland=70;Neil Mellor|Mellor=76;Stephen Warnock|Warnock=78;Salif Diao|Diao=80",
"kd-mu-99":"David May=78",
"kd-gs-2000":"Tugay Kerimoğlu=50;Márcio Mixirica|Marcio=80;Kerem İnan=90;Mehmet Bölükbaşı|Bölükbaşı=94",
"kd-inter-10":"Francesco Toldo|Toldo=58;Marko Arnautović=52;Patrick Vieira=45;Paolo Orlandoni|Orlandoni=95",
"kd-barca-09":"Albert Jorquera|Jorquera=90",
"kd-milan-07":"Alessandro Costacurta=60;Serginho=60;Giuseppe Favalli=78;Ricardo Oliveira=72;Marco Borriello=70",
"kd-chelsea-05":"Adrian Mutu=60;Celestine Babayaro|Babayaro=72;Mikael Forssell|Forssell=80;Lenny Pidgeley|Pidgeley=95;Nuno Morais=94",
"izlanda":"Brynjar Gunnarsson=80;Jóhannes Karl Guðjónsson|Johannes Karl Gudjonsson|Guðjónsson=84;Arnar Gunnlaugsson=86;Þórður Guðjónsson|Thordur Gudjonsson=88;Þorvaldur Örlygsson|Thorvaldur Orlygsson=95;Lárus Sigurðsson|Larus Sigurdsson=92;Eggert Jónsson=93;Rúnar Alex Rúnarsson=66;Hákon Valdimarsson|Hakon Valdimarsson=78",
"gsbr":"Mariano=45;Carlos Vinícius=52;Tetê=44;Jô=55;Cris=56;Flávio Conceição=62;Gustavo Assunção=78;César Prates=80;Bruno Quadros=84;Christian=86;Felipe=82;Márcio Mixirica|Marcio=76",
"trdeut":"Can Uzun=38;Yunus Mallı=46;Olcay Şahan=44;Hasan Ali Kaldırım=42;Ümit Karan=48;Tayfur Havutçu=56;Serhat Akın=58;Ogün Temizkanoğlu=66;Ceyhun Gülselam=68;Onur Bulut=64;Ömer Erdoğan=74;Ahmet Dursun=70;Volkan Yaman=84",
"alman3b":"Reinhard Saftig|Saftig=74;Reiner Hollmann|Hollmann=66;Sigi Held|Siegfried Held|Held=80;Hans-Peter Briegel|Briegel=64;Holger Osieck|Osieck=70;Friedel Rausch|Rausch=92",
"trgk":"Cenk Gönen=50;Hakan Arıkan=66;Fevzi Tuncay=62",
"ikiulke":"Brahim Díaz=30;Iñaki Williams=34;Nacer Chadli=60;Geoffrey Kondogbia=58;Houssem Aouar=62;Zvonimir Boban=50;Alen Bokšić=66;Raimundo Orsi|Orsi=92;Josef Bican|Bican=84",
"sm-it2":"Giovanni Ferrari=90;Tarcisio Burgnich|Burgnich=80;Pietro Paolo Virdis|Virdis=84;Carlo Ancelotti=40;Claudio Garella|Garella=92;Massimo Mauro=90;Giuseppe Galderisi|Galderisi=92;Aldo Maldera|Maldera=93;Giorgio Ghezzi|Ghezzi=95;Sergio Cervato|Cervato=95;Luigi Allemandi|Allemandi=97;Guglielmo Gabetto|Gabetto=96",
"hc-real":"Jacinto Quincoces|Quincoces=95;Enrique Fernández Viola|Enrique Fernández=94;Paco Bru=98",
"hc-barca":"Josep Samitier=78;Lucien Muller=88;Joaquim Rifé|Rifé=86;Laureano Ruiz=90;Salvador Artigas=88;Enrique Fernández Viola|Enrique Fernández=94;Roque Olsen=92;Josep Planas=97",
"hc-mu":"Jimmy Murphy=74;Walter Crickmer|Crickmer=88;Scott Duncan=92;Herbert Bamlett|Bamlett=95;Lal Hilditch|Hilditch=97;John Chapman=94",
"hc-che":"Ray Wilkins=62;Graham Rix=74;Eddie McCreadie|McCreadie=82;Ken Shellito|Shellito=88;Ron Suart=93;David Calderhead|Calderhead=95",
"hc-liv":"Matt McQueen=95;David Ashworth|Ashworth=97;John McKenna=93",
"hc-tot":"Doug Livermore=84;Ray Clemence=70;Clive Allen=72;Jimmy Anderson=94;Joe Hulme=92;Peter McWilliam|McWilliam=93;Billy Minter=97;Percy Smith=97;John Cameron=95",
"hc-milan":"Luis Carniglia|Carniglia=80;Gustavo Giagnoni|Giagnoni=88;Giuseppe Marchioro|Marchioro=92;Lajos Czeizler|Czeizler=84;Ettore Puricelli|Hector Puricelli|Puricelli=90",
"hc-inter":"Luigi Radice|Gigi Radice|Radice=82;Armando Castellazzi|Castellazzi=96;Giovanni Ferrari=92",
"hc-bayern":"Reinhard Saftig|Saftig=88;Richard Kohn|Kohn|Dombi=95",
"hc-psg":"Robert Vicot|Vicot=93;Pierre Phelipon|Phelipon=96;Lucien Leduc=94",
"kp-rey":"Club Ciclista de San Sebastián|Club Ciclista|Ciclista=97"};
const N={'izlanda':"2026'ya kadar",'gsbr':"2026'ya kadar",'trdeut':"2026'ya kadar"};
// Takma ad düzeltmeleri: başka bir oyuncunun, kulübün ya da markanın adı takma ad olarak karışmış
const D={'formamarka':{Hoops:'Hoops|Hoops Sport'},'millilakap':{Haydutlar:'Haçlılar|Crusaders|Jvarosnebi'},'eu-ku-1049-arg':{'Tino Costa':'Tino Costa'},'dg-buenosaires':{'Tino Costa':'Tino Costa'}};
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ı/g,'i').replace(/ø/g,'o').replace(/đ/g,'d').replace(/ł/g,'l');
let n=0,s=0;
for(const[id,v]of Object.entries(S)){const p=G[id];if(!p){console.log('YOK',id);continue}
 for(const ad of v.split(';')){const i=p.a.findIndex(x=>nrm(x.split('|')[0])===nrm(ad));if(i<0)continue;p.a.splice(i,1);if(p.r)p.r.splice(i,1);s++}}
for(const[id,v]of Object.entries(E)){const p=G[id];if(!p){console.log('YOK',id);continue}
 const var_=new Set(p.a.map(x=>nrm(x.split('|')[0])));
 for(let x of v.split(';')){const ayri=x[0]==='!';if(ayri)x=x.slice(1);const[ad,r]=x.split('='),c=ad.split('|')[0];if(var_.has(nrm(c)))continue;
  const es=!ayri&&Object.keys(TAK).find(k=>nrm(k)===nrm(c)),t=(es?[...new Set([...TAK[es].split('|'),...ad.split('|').slice(1)])]:ad.split('|')).join('|');
  if(p.r){const i=p.r.findIndex(y=>y>+r),j=i<0?p.r.length:i;p.a.splice(j,0,t);p.r.splice(j,0,+r)}
  else p.a.splice(Math.round(p.a.length*r/100),0,t);                       // puansız soruda sıra bilinirliği verir
  var_.add(nrm(c));n++;if(process.argv.includes('--yaz'))console.log(id,t,r)}}
for(const[id,v]of Object.entries(N))if(G[id])G[id].n=v;
for(const[id,v]of Object.entries(D))if(G[id])G[id].a=G[id].a.map(x=>v[x.split('|')[0]]||x);
fs.writeFileSync(F,h.replace(RE,(_,a,b,c)=>a+JSON.stringify(B)+c));console.log(n,'cevap eklendi ·',s,'cevap silindi ·',B.length,'soru');

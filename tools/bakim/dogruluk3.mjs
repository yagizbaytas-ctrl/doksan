// Doğruluk kontrolü 3 (Aralık 2026): kaynakla karşılaştırmanın ikinci turu. dogruluk2.mjs'ten sonra çalışır.
//   node tools/bakim/dogruluk3.mjs      (iki kez çalıştırmak zararsız)
import fs from 'fs';
const F=new URL('../../index.html',import.meta.url),h=fs.readFileSync(F,'utf8'),RE=/(<script id="bankData" type="application\/json">)([\s\S]*?)(<\/script>)/;
const B=JSON.parse(h.match(RE)[2]),G=Object.fromEntries(B.map(p=>[p.id,p]));
// Silinenler
const S={
'sm-it2':'Luigi Allemandi',         // Juventus şampiyonluğu 1925–26, Serie A'dan önce (Wikipedia)
'afrikayilin':'Laurent Pokou',      // ödülü hiç kazanmadı (Wikipedia)
'tekkulup':'Cüneyt Tanman',         // 1975–76'da Giresunspor'da kiralık oynadı (Wikipedia, Wikidata)
'hayvanlakap':'René Higuita',       // lakabı "El Loco"; akrep, vuruşunun adı (Wikipedia)
'stadfut':'Carlos Belmonte;Dino Manuzzi', // biri belediye başkanı ve mimar (La Liga), öbürü iş insanı ve başkan (Cesena)
'no-bjk10':'Daniel Pancu',          // 9 ve 1 numarayı giydi (Hürriyet)
'emekliforma':'Cobi Jones;Andrés Escobar'}; // kulüpleri 13'ü ve 2'yi resmen emekli etmedi (lagalaxy.com, Infobae)
// Soru metni: listede piyasa değeri tam 50 milyon €'ya çıkmış sekiz futbolcu var (Transfermarkt), "aşmış" onları dışarıda bırakıyordu
const Q={
'tm-sl50m':"Süper Lig'de forma giymiş, piyasa değeri bir dönem en az 50 milyon € olmuş bir futbolcu"};
// Mevcut cevaba eklenen takma adlar
const T={
'afrikayilin':{'Badou Zaki':'Ezzaki Badou'},
'fbcoach':{'Miroslav Kokotović':'Mirko Kokotović'},
'fb-hoca':{'Miroslav Kokotović':'Mirko Kokotović'},
'dksarki':{'Jungkook':'Jung Kook'},
'hc-real':{'Paco Bru':'Francisco Bru'}};
// Eklenenler: ad|takma ad = bilinirlik puanı. Aynı adlı futbolcularla karışmasın diye takma adlar yalnızca burada yazanlar.
const E={
// Beşiktaş formasıyla maça çıkanlar: dördü Transfermarkt maç kayıtlarından (ilk maçları 2019–2025), Bebé ve Júlio Alves Wikipedia'dan (2011–12)
"bjkpt":"João Mário=52;Tiago Djaló=62;Jota Silva=66;Pedro Rebocho=78;Bebé|Tiago Manuel Dias Correia=58;Júlio Alves|Júlio Regufe Alves=88",
"fbcoach":"József Schweng|Schweng=97;James Donnelly|Donnelly=97;Sándor Nemes|Nemes=97;Mitsos Dimitropoulos|Dimitropoulos=97;Peter Molloy|Molloy=96;Jimmy McCormick|McCormick=97;Žarko Mihajlović=96;Abdulah Gegić|Abdullah Gegiç|Gegić=94;Constantin Teașcă|Teașcă=95;Kálmán Mészöly|Mészöly=95;Pál Csernai|Csernai=92",
"alman3b":"Horst Buhtz|Buhtz=94",
"trcoach":"Ünal Karaman=90;Oğuz Çetin=84",
"fb-baskan":"Tevfik Taşçı=96;Hakkı Saffet Tarı=97;Galip Kulaksızoğlu=92;Arif Emirzade=97;Mehmet Hulusi Bey|Hulusi Bey=97;Nazım Bey=97;Ahmet Nuri Sekizinci=97",
"eu-kral-IT1":"Guglielmo Gabetto|Gabetto=92",
"rk-rekor":"Willie Groves|Groves=98;Johnny Morris=97",
"dksarki":"Queen=70;Andrea Bocelli|Bocelli=60;David Guetta|Guetta=55;Megan Thee Stallion=66;EJae=88;IShowSpeed|Speed=64;Bob Sinclar=80;Chumbawamba=84;Lumidee=86;Fatman Scoop=86;Atomic Kitten=88;RedOne=84;Carlinhos Brown=88;Nora Fatehi=85;Vegedream=88;Patrizio Buanne=95;Adelén=93;Balqees=94;Rahma Riad=95;Manal=95;Sanjoy=95;Paul Engemann=96;Sounds of Blackness=95;Amadou & Mariam|Amadou ve Mariam=93;Gary Pine=97;TKZee=97;Dario G=93;Arlindo Cruz=96;Apollo 440=93",
"united":"Boston United=94;Sutton United=93;Ebbsfleet United=96;Maidstone United=96",
"karadeniz":"Akçaabat Sebatspor|Sebatspor=80",
"plhayvan":"Huddersfield Town|Huddersfield=90",
"hc-real":"Arthur Johnson=98;Juan de Cárcer=98;Pedro Llorente=98;Santiago Bernabéu|Bernabéu=88;José Berraondo|Berraondo=98;José Quirante|Quirante=98;Lippo Hertzka|Hertzka=97;Robert Firth|Firth=98;Juan Armet=98;Ramón Encinas|Encinas=98;Baltasar Albéniz|Albéniz=98;Michael Keeping|Keeping=97;Héctor Scarone|Scarone=95;Juan Antonio Ipiña|Ipiña=97;Manuel Fleitas|Fleitas=97",
"hc-barca":"Jesza Poszony|Poszony=98;Alf Spouncer|Spouncer=98;Ralph Kirby=98;Richard Kohn|Kohn|Dombi=97;Romà Forns|Forns=98;James Bellamy=98;Ramón Zabalo|Zabalo=97;Franz Platko|Ferenc Plattkó|Platko=95;Patrick O'Connell=95;Ramón Guzmán=98;Joan Josep Nogués|Nogués=98;Ramón Llorens=98;Sandro Puppo|Puppo=95;Domingo Balmanya|Balmanya=95;Enric Rabassa|Rabassa=98;Ljubiša Broćić|Broćić=96;Enrique Orizaola|Orizaola=97;Luis Miró=97;Josep Gonzalvo=97;César Rodríguez=92;Vicente Sasot|Sasot=98;Josep Seguer|Seguer=97;José Luis Romero=97;Antonio de la Cruz=96",
"hc-mu":"A. H. Albut|Albut=98;James West=98;T. J. Wallworth|Wallworth=98;John Bentley=98;Jack Robson=97",
"hc-che":"John Tait Robertson|Jacky Robertson=97;William Lewis=98;Leslie Knighton|Knighton=97;Billy Birrell|Birrell=96;Bobby Gould=94;Steve Holland=88",
"hc-liv":"William Edward Barclay|Barclay=97;George Patterson=97",
"hc-inter":"Árpád Weisz|Weisz=93;Carlo Carcano|Carcano=96;Aldo Olivieri=96;Alfredo Foni|Foni=93;Aldo Campatelli|Campatelli=97;Annibale Frossi|Frossi=96;Luigi Ferrero=98;Jesse Carver|Carver=96;Giuseppe Bigogno|Bigogno=97;Camillo Achilli|Achilli=98;Heriberto Herrera=92;Enea Masiero|Masiero=97;Giuseppe Chiappella|Chiappella=94;Rino Marchesi|Marchesi=94;Mario Corso|Corso=86;Corrado Verdelli|Verdelli=94",
"hc-juve":"Jenő Károly=98;Carlo Carcano|Carcano=94;Virginio Rosetta=96;Giovanni Ferrari=95;Luis Monti=94;Renato Cesarini|Cesarini=92;Jesse Carver|Carver=96;György Sárosi|Sárosi=94;Aldo Olivieri=97;Sandro Puppo|Puppo=96;Ljubiša Broćić|Broćić=96;Paulo Amaral=95;Eraldo Monzeglio|Monzeglio=96;Ercole Rabitti|Rabitti=98;Armando Picchi|Picchi=90;Rino Marchesi|Marchesi=92",
"hc-psg":"Ilija Pantelić|Pantelić=96;Pierre Alonzo=97;Camille Choquier|Choquier=97;Christian Coste=97",
"hc-milan":"Vittorio Pozzo|Pozzo=90;Adolfo Baloncieri|Baloncieri=97;William Garbutt|Garbutt=95;Hermann Felsner|Felsner=97;Giuseppe Bigogno|Bigogno=97;Arrigo Morselli|Morselli=98;Giuseppe Viani|Gipo Viani|Viani=94;Luigi Bonizzoni|Bonizzoni=97;Arturo Silvestri=96;Paolo Barison|Barison=97;Massimo Giacomini|Giacomini=95;Italo Galbiati|Galbiati=94;Giorgio Morini=96",
"no-real9":"Javier Saviola|Saviola=70",
"no-psg10":"Hatem Ben Arfa|Ben Arfa=62;Stéphane Sessègnon|Sessègnon=72;Branko Bošković|Bošković=82",
"no-mu7":"Andrei Kanchelskis|Kanchelskis=78",
"no-milan9":"Jean-Pierre Papin|Papin=76;Patrick Kluivert|Kluivert=66;Mark Hateley|Hateley=84;Pietro Paolo Virdis|Virdis=86;Pierino Prati|Prati=86"};
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ı/g,'i').replace(/ø/g,'o').replace(/đ/g,'d').replace(/ł/g,'l');
const ad=x=>nrm(x.split('|')[0]);
let n=0,s=0;
for(const[id,v]of Object.entries(S))for(const k of v.split(';')){const p=G[id],i=p.a.findIndex(x=>ad(x)===nrm(k));if(i<0)continue;p.a.splice(i,1);if(p.r)p.r.splice(i,1);s++}
for(const[id,v]of Object.entries(Q))G[id].q=v;
for(const[id,v]of Object.entries(T))for(const[k,t]of Object.entries(v)){const p=G[id],i=p.a.findIndex(x=>ad(x)===nrm(k));if(i<0)console.log('YOK',id,k);else if(!p.a[i].split('|').includes(t))p.a[i]+='|'+t}
for(const[id,v]of Object.entries(E)){const p=G[id];
 for(const x of v.split(';')){const[t,r]=x.split('=');if(p.a.some(y=>ad(y)===ad(t)))continue;
  if(p.r){const i=p.r.findIndex(y=>y>+r),j=i<0?p.r.length:i;p.a.splice(j,0,t);p.r.splice(j,0,+r)}
  else p.a.splice(Math.round(p.a.length*r/100),0,t);                       // puansız soruda sıra bilinirliği verir
  n++}}
fs.writeFileSync(F,h.replace(RE,(_,a,b,c)=>a+JSON.stringify(B)+c));console.log(n,'cevap eklendi ·',s,'cevap silindi ·',B.length,'soru');

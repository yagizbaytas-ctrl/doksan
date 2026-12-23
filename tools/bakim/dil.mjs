// Soru cümlelerini ve notları konuşma diline çevirir. index.html içindeki bankayı yerinde değiştirir; yalnızca q ve n alanlarına dokunur.
// Yeni üretilen sorulardan sonra yeniden çalıştırılabilir (ikinci kez çalışınca bir şey değişmez): node tools/bakim/dil.mjs [index.html] [--dene]
import fs from 'node:fs';
const yol=process.argv.slice(2).find(a=>!a.startsWith('--'))||new URL('../../index.html',import.meta.url).pathname,dene=process.argv.includes('--dene');
const s=fs.readFileSync(yol,'utf8'),m=s.match(/<script id="bankData"[^>]*>([\s\S]*?)<\/script>/),B=JSON.parse(m[1]);
if(JSON.stringify(B)!==m[1])throw Error('banka biçimi beklenenden farklı');
// kulüplerin bulunma hâli (okunuşa göre)
const DE=Object.fromEntries(`Ajax'ta,Arsenal'de,Aston Villa'da,Atlético Madrid'de,Barcelona'da,Bayer Leverkusen'de,Bayern Münih'te,Benfica'da,Beşiktaş'ta,Borussia Dortmund'da,Celtic'te,Chelsea'de,Everton'da,Fenerbahçe'de,Fiorentina'da,Galatasaray'da,Inter'de,Juventus'ta,Lazio'da,Liverpool'da,Manchester City'de,Manchester United'da,Marsilya'da,Milan'da,Monaco'da,Napoli'de,Newcastle'da,PSG'de,PSV'de,Parma'da,Porto'da,Real Madrid'de,Roma'da,Schalke'de,Sevilla'da,Sporting'de,Torino'da,Tottenham'da,Trabzonspor'da,Valencia'da,Villarreal'de`.split(',').map(x=>[x.replace(/'[^']*$/,''),x]));
const de=x=>{if(!DE[x])throw Error('bulunma hâli yok: '+x);return DE[x]};
// tek tek yazılanlar: eski → [yeni, nota eklenecek]
const SKK='Şampiyon Kulüpler Kupası da sayılır',TEK={
"Avrupa Altın Ayakkabı kazanmış bir futbolcu":["Altın Ayakkabı'yı (Avrupa gol kralı) kazanmış bir futbolcu"],
"Şampiyonlar Ligi'nin grup/lig aşamasında oynamış bir Türk kulübü":["Şampiyonlar Ligi'nde gruplara kalmış bir Türk kulübü"],
"Avrupa Kupası / Şampiyonlar Ligi kazanmış bir kulüp":["Şampiyonlar Ligi'ni kazanmış bir kulüp",SKK],
"Avrupa Kupası/Şampiyonlar Ligi'ni hem oyuncu hem teknik direktör olarak kazanmış biri":["Şampiyonlar Ligi'ni hem futbolcu hem teknik direktör olarak kazanmış biri",SKK],
"Avrupa Kupası / Şampiyonlar Ligi finali oynamış ama kupayı hiç kazanamamış bir kulüp":["Şampiyonlar Ligi'nde final oynamış ama kupayı hiç alamamış bir kulüp",SKK],
"Süper Lig'de (1. Lig) oynamış bir İstanbul kulübü":["Süper Lig'de oynamış bir İstanbul kulübü","eski adıyla 1. Lig de sayılır"],
"Dünya Kupası Altın Top (en iyi oyuncu) kazanmış bir futbolcu":["Dünya Kupası'nın en iyi oyuncusu (Altın Top) seçilmiş bir futbolcu"],
"Fransa Ligue 1 şampiyonu olmuş bir kulüp":["Fransa'da şampiyon olmuş bir kulüp"],
"Portekiz Ligi şampiyonu olmuş bir kulüp":["Portekiz'de şampiyon olmuş bir kulüp"],
"Hollanda Eredivisie şampiyonu olmuş bir kulüp":["Hollanda'da şampiyon olmuş bir kulüp"],
"İskoçya Ligi şampiyonu olmuş bir kulüp":["İskoçya'da şampiyon olmuş bir kulüp"],
"Premier Lig'in 1992'deki 22 kurucu kulübünden biri":["Premier Lig'in ilk sezonunda (1992–93) oynamış bir kulüp"],
"Dünya Kupası gol kralı olmuş bir futbolcu":["Dünya Kupası'nda gol kralı olmuş bir futbolcu"],
"Dünya Kupası ya da Avrupa Şampiyonası'nda altın golle maçı bitirmiş bir futbolcu":["Dünya Kupası'nda ya da Avrupa Şampiyonası'nda altın gol atmış bir futbolcu"],
"Tek bir Dünya Kupası finalinde en az 2 gol atmış bir futbolcu":["Bir Dünya Kupası finalinde en az 2 gol atmış bir futbolcu"],
"Türkiye'nin 2002 Dünya Kupası'nda gol atmış bir futbolcu":["2002 Dünya Kupası'nda Türkiye formasıyla gol atmış bir futbolcu"],
"Türkiye'nin Euro 2024'te gol atmış bir futbolcu":["Euro 2024'te Türkiye formasıyla gol atmış bir futbolcu"],
"Türkiye'nin Avrupa Şampiyonası'nda gol atmış bir oyuncusu":["Avrupa Şampiyonası'nda Türkiye formasıyla gol atmış bir futbolcu"],
"Bir Dünya Kupası'nda Türkiye adına gol atmış bir futbolcu":["Dünya Kupası'nda Türkiye formasıyla gol atmış bir futbolcu"],
"Bir Dünya Kupası ya da Avrupa Şampiyonası'nda Türkiye'ye gol atmış bir futbolcu":["Dünya Kupası'nda ya da Avrupa Şampiyonası'nda Türkiye'ye gol atmış bir futbolcu"],
"Almanya'da doğmuş, Türkiye A Milli Takımı'nda oynamış bir futbolcu":["Almanya'da doğup Türkiye Milli Takımı'nda oynamış bir futbolcu"],
"Süper Lig'i hem oyuncu hem teknik direktör olarak kazanmış biri":["Süper Lig'de hem futbolcu hem teknik direktör olarak şampiyon olmuş biri"],
"Süper Lig'de forma giymiş, piyasa değeri bir dönem en az 50 milyon € olmuş bir futbolcu":["Süper Lig'de oynamış, piyasa değeri bir ara 50 milyon euroyu bulmuş bir futbolcu"],
"El Clásico (Real Madrid–Barcelona) maçında gol atmış bir futbolcu":["El Clásico'da (Real Madrid–Barcelona) gol atmış bir futbolcu"],
"Kuzey Londra derbisi (Arsenal–Tottenham) maçında gol atmış bir futbolcu":["Kuzey Londra derbisinde (Arsenal–Tottenham) gol atmış bir futbolcu"],
"Derby d'Italia (Juventus–Inter) maçında gol atmış bir futbolcu":["Derby d'Italia'da (Juventus–Inter) gol atmış bir futbolcu"],
"Der Klassiker (Bayern–Dortmund) maçında gol atmış bir futbolcu":["Der Klassiker'de (Bayern–Dortmund) gol atmış bir futbolcu"],
"Avrupa Şampiyonası'nda turnuvanın en iyi oyuncusu seçilmiş bir futbolcu":["Avrupa Şampiyonası'nın en iyi oyuncusu seçilmiş bir futbolcu"],
"Dünya Kupası'nda turnuvanın en iyi genç oyuncusu seçilmiş bir futbolcu":["Dünya Kupası'nın en iyi genç oyuncusu seçilmiş bir futbolcu"],
"Şampiyonlar Ligi'nde bir sezonu gol kralı bitirmiş bir futbolcu":["Şampiyonlar Ligi'nde gol kralı olmuş bir futbolcu"],
"Bir Avrupa Şampiyonası'nda en çok gol atan oyuncu olmuş bir futbolcu":["Avrupa Şampiyonası'nda gol kralı olmuş bir futbolcu"],
"Şampiyonlar Ligi'nde çeyrek final oynanan 2007–08 sezonunda Fenerbahçe kadrosunda olan bir futbolcu":["2007–08'de Şampiyonlar Ligi'nde çeyrek final oynayan Fenerbahçe'nin kadrosundan bir futbolcu"],
"Bütün profesyonel kariyerini tek bir kulüpte geçirmiş bir futbolcu":["Kariyeri boyunca tek kulüpte oynamış bir futbolcu"],
"Boyu 2 metre ya da daha uzun olan bir futbolcu":["Boyu en az 2 metre olan bir futbolcu"],
"Boyu 1,66 ya da daha kısa olan bir futbolcu":["Boyu 1,66'yı geçmeyen bir futbolcu"],
"Fenerbahçe'yi lig şampiyonu yapmış bir teknik direktör":["Fenerbahçe'yi şampiyon yapmış bir teknik direktör"],
"Fenerbahçe'de oynamış ve Dünya Kupası ya da Avrupa Şampiyonası kazanmış bir futbolcu":["Fenerbahçe'de oynamış, Dünya Kupası'nı ya da Avrupa Şampiyonası'nı kazanmış bir futbolcu"],
"Fenerbahçe'nin 6–0 kazandığı 2002'deki Galatasaray derbisinde gol atmış bir futbolcu":["Fenerbahçe'nin Galatasaray'ı 6–0 yendiği derbide (2002) gol atmış bir futbolcu"],
"Fenerbahçe Spor Kulübü başkanlığı yapmış biri":["Fenerbahçe'de başkanlık yapmış biri"],
"Galatasaray ya da Beşiktaş başkanlığı yapmış biri":["Galatasaray'da ya da Beşiktaş'ta başkanlık yapmış biri"],
"2025–26 sezonunda Fenerbahçe forması giymiş bir futbolcu":["2025–26 sezonunda Fenerbahçe'de oynamış bir futbolcu"],
"Gerrard'ın ayağının kaydığı 2013–14 sezonunda Liverpool forması giymiş bir futbolcu":["Gerrard'ın ayağının kaydığı 2013–14 sezonunda Liverpool'da oynamış bir futbolcu"],
"Hem Dünya Kupası hem Avrupa Şampiyonası kazanmış bir futbolcu":["Hem Dünya Kupası'nı hem Avrupa Şampiyonası'nı kazanmış bir futbolcu"],
"En az 4 Dünya Kupası'nın kadrosunda yer almış bir futbolcu":["En az 4 Dünya Kupası'na gitmiş bir futbolcu"],
"35 yaşında ya da daha yaşlıyken Dünya Kupası'nda gol atmış bir futbolcu":["35 yaşını doldurduktan sonra Dünya Kupası'nda gol atmış bir futbolcu"],
"Dünya Kupası'nda penaltı atışlarında topu gole çeviremeyen bir futbolcu":["Dünya Kupası'nda seri penaltılarda atışını kaçırmış bir futbolcu"],
"İngiltere, Almanya, İtalya, Fransa, İspanya, Brezilya, Arjantin ya da Hollanda milli takımında 100 maça ulaşmış bir futbolcu":["İngiltere, Almanya, İtalya, Fransa, İspanya, Brezilya, Arjantin ya da Hollanda milli takımında en az 100 maç oynamış bir futbolcu"],
"Ülkesinin milli takımının en golcü futbolcusu olan ya da bir dönem olmuş biri":["Milli takımının gol rekorunu elinde tutan ya da bir ara tutmuş bir futbolcu"],
"Ballon d'Or'da ilk üçe girmiş ama ödülü hiç kazanamamış bir futbolcu":["Ballon d'Or'da ilk üçe girmiş ama ödülü hiç alamamış bir futbolcu"],
"Kıtalararası Kupa ya da Kulüpler Dünya Kupası kazanmış bir kulüp":["Kıtalararası Kupa'yı ya da Kulüpler Dünya Kupası'nı kazanmış bir kulüp"],
"UEFA Süper Kupa kazanmış bir kulüp":["UEFA Süper Kupa'yı kazanmış bir kulüp"],
"Almanya Kupası (DFB-Pokal) kazanmış bir kulüp":["Almanya Kupası'nı (DFB-Pokal) kazanmış bir kulüp"],
"İtalya Kupası (Coppa Italia) kazanmış bir kulüp":["İtalya Kupası'nı (Coppa Italia) kazanmış bir kulüp"],
"İspanya Kral Kupası (Copa del Rey) kazanmış bir kulüp":["İspanya Kral Kupası'nı (Copa del Rey) kazanmış bir kulüp"],
"Şampiyonlar Ligi ya da Şampiyon Kulüpler Kupası'nı kaptan olarak kazanmış bir futbolcu":["Şampiyonlar Ligi'ni ya da Şampiyon Kulüpler Kupası'nı kaptan olarak kazanmış bir futbolcu"],
"2023 yazında Suudi Arabistan'a transfer olan bir futbolcu":["2023 yazında Suudi Arabistan'a giden bir futbolcu"],
"Hat-trick yaptığı maçı takımı kazanamayan bir futbolcu":["Hat-trick yapmasına rağmen takımı kazanamamış bir futbolcu"],
"Bir Türk kulübünden en az 15 milyon € bonservisle satılmış bir futbolcu":["Bir Türk kulübünün en az 15 milyon euroya sattığı bir futbolcu"]};
// kalıplar, sırayla
const KUPA={'Dünya Kupası':"'nı",'Avrupa Şampiyonası':"'nı",'Copa América':"'yı",'Afrika Uluslar Kupası':"'nı",'Asya Kupası':"'nı",'Türkiye Kupası':"'nı",'Konferans Ligi':"'ni",'Konfederasyonlar Kupası':"'nı",'Copa Libertadores':"'i",'Kupa Galipleri Kupası':"'nı",'FA Cup':"'ı",'Şampiyonlar Ligi':"'ni"};
const KAL=[
[/^Hem (.+) hem (.+) formasıyla resmi maça çıkmış bir futbolcu$/,(_,a,b)=>`Hem ${de(a)} hem ${de(b)} oynamış bir futbolcu`],
[/^Hem (.+) hem (.+'[dt][ae]) forma giymiş bir futbolcu$/,(_,a,b)=>`Hem ${/'[dt][ae]$/.test(a)?a:de(a)} hem ${b} oynamış bir futbolcu`],
[/^(.+'[dt][ae]) forma giymiş(?:,| ve) Türkiye'de de oynamış/,"Hem $1 hem Türkiye'de oynamış"],
[/^(.+) (?:forma giymiş|oynamış) ve kariyerinde Şampiyonlar Ligi kazanmış/,"$1 oynamış, Şampiyonlar Ligi'ni de kazanmış"],
[/forma giymiş bir/,'oynamış bir'],[/forma giymiş ünlü/,'oynamış ünlü'],[/forma giymiş (?=Afrikalı|yabancı)/,'oynamış '],[/forma giydiği/,'oynadığı'],
[/birlikte sahaya çıktığı bir takım arkadaşı$/,'birlikte oynadığı bir futbolcu'],
[/(\d+) milyon € bonservis ödediği/,'$1 milyon euroya aldığı'],[/(\d+) milyon € bonservisle sattığı/,'$1 milyon euroya sattığı'],[/(\d+) milyon € bonservisle transfer olmuş/,'$1 milyon euroya transfer olmuş'],[/milyon €'yu/,'milyon euroyu'],
[/numarayı giymiş/,'numara giymiş'],
[/^Bir dönem formasını giydiği (.+) sonradan gol atmış/,'Eski takımı $1 gol atmış'],
[/teknik direktörlük yaptığı bir/,'çalıştırdığı bir'],
[/^Süper Lig'de gol krallığı yaşamış/,"Süper Lig'de gol kralı olmuş"],[/^Premier Lig gol krallığı yaşamış/,"Premier Lig'de gol kralı olmuş"],[/^(La Liga|Serie A|Bundesliga) gol krallığı yaşamış/,"$1'da gol kralı olmuş"],
[/forması ile/,'formasıyla'],[/(Brezilya|Arjantin|Almanya|İngiltere|Fransa|Fenerbahçe) adına/,'$1 formasıyla'],
[/maça kaptan olarak çıkmış/,'kaptanlık yapmış'],
[/^(Galatasaray–Fenerbahçe|Galatasaray–Beşiktaş|Fenerbahçe–Beşiktaş) maçında/,'$1 derbisinde'],
[/ sahaya çıkmış bir futbolcu$/,' oynamış bir futbolcu'],
[/^Hem (İngiltere|İspanya|İtalya) hem (İspanya|İtalya|Almanya) şampiyonu olmuş/,"Hem $1'$1 hem $2'$2 şampiyon olmuş"],
[/^UEFA Kupası \/ Avrupa Ligi kazanmış/,"Avrupa Ligi'ni ya da UEFA Kupası'nı kazanmış"],
[new RegExp(`^(${Object.keys(KUPA).join('|')}) kazanmış bir`),(_,k)=>`${k}${KUPA[k]} kazanmış bir`],
[/yalnızca bir kez/,'sadece bir kez']];
const UL={İngiltere:"de",İspanya:"da",İtalya:"da",Almanya:"da"};
const soru=q=>{if(TEK[q])return TEK[q][0];for(const[r,y]of KAL)q=q.replace(r,y);return q.replace(/'(İngiltere|İspanya|İtalya|Almanya)(?= )/g,(_,u)=>"'"+UL[u])};
const buyuk=t=>t&&t[0].toLocaleUpperCase('tr')+t.slice(1),kucuk=t=>/^(Tüm|Geçici|Lig|Seri|Son)/.test(t)?t[0].toLocaleLowerCase('tr')+t.slice(1):t;
const not=(n,ek)=>{let p=(n||'').split(' · ').filter(Boolean);if(ek)p.push(ek);
  p=p.map(t=>t.replace(/ŞL'de/g,"Şampiyonlar Ligi'nde").replace('K. Makedonya','Kuzey Makedonya').replace(/geçici (görev yapanlar|olanlar) dahil/i,'geçici hocalar da sayılır').replace('kiralıklar dahil','kiralık gittikleri de sayılır').replace(/altyapı hariç/i,'altyapı sayılmaz')
    .replace(/^ligde en az 5 maç$/,'o sezon ligde en az 5 maç oynamış').replace(/^(ligde en az 5 ya da )?Şampiyonlar Ligi'nde en az 3 maç$/,"o sezon $1Şampiyonlar Ligi'nde en az 3 maç oynamış").replace(/^en az 2 maç$/,'en az 2 maçta kaptan').replace(/^en az 10 maç birlikte$/,'birlikte en az 10 maç oynamış').replace('aynı dönemde takımda olmak yeterli','aynı dönemde takımda olması yeter').replace(/^(Transfermarkt asist sayımı|Transfermarkt sayımı)$/,"asistler Transfermarkt'a göre").replace(/^Transfermarkt boyu$/,"boylar Transfermarkt'a göre").replace(/^Transfermarkt$/,"Transfermarkt'a göre"));
  // parçalardan birinde virgül varsa ayrı cümle, yoksa virgülle bağla
  return p.some(t=>t.includes(','))?p.map(buyuk).join('. '):buyuk(p.map((t,i)=>i?kucuk(t):t).join(', '))};
let dq=0,dn=0;const ornek=[];
for(const b of B){const q=soru(b.q),n=not(b.n,TEK[b.q]?.[1]);if(q!==b.q){dq++;ornek.push([b.q,q])}if(n!==(b.n||'')){dn++;b.n=n}b.q=q}
for(const q of new Set(Object.keys(TEK)))if(dene&&!ornek.some(o=>o[0]===q))console.log('bulunamadı:',q);
console.log(`${dq} soru, ${dn} not değişti`);
if(dene)fs.writeFileSync('/dev/stdout',ornek.map(o=>o.join('  →  ')).join('\n')+'\n');
else if(dq||dn)fs.writeFileSync(yol,s.replace(m[1],()=>JSON.stringify(B)));

# cesit kümelerine elle düzeltme (alanlar binlik/duzelt.py'deki gibi)
ATLA=set();NIS=set();PUAN={};SORU_={}
SEC=set(json.load(open('/home/user/cesit/kume.json'))['S'])
SLN.update({'Billy Minter':(8,1888,0),"Taffy O'Callaghan":(8,1906,0),'John Duncan':(8,1949,0),'Baltazar':(16,1959,0),'Dominique Rocheteau':(30,1955,0),'George Weah':(75,1966,0),'Fábio Pinto':(10,1980,0),'Robert Špehar':(13,1970,0),'João Batista':(14,1975,0),'Francesco Colonnese':(12,1971,0),
 'Giray Kaçar':(10,1985,1),'Piotr Brożek':(14,1983,0),'Onur Kıvrak':(18,1988,1),'Yusuf Şimşek':(11,1975,1),'Emre Aşık':(20,1973,1),'Cihan Haspolatlı':(12,1980,1),'Guillermo Franco':(26,1976,0),'Radu Niculescu':(14,1975,0),'Thomas Christiansen':(18,1973,0),'Demetrio Albertini':(40,1971,0),'Ivan Campo':(20,1974,0),
 'Gabriel Batistuta':(75,1969,0),'Antonio Cassano':(55,1982,0),'Emerson':(45,1976,0),'Márcio Amoroso':(28,1974,0),'Kristjan Asllani':(26,2002,0),'Devis Vásquez':(12,1998,0),'Sidiki Chérif':(8,2006,0),'Rade Krunić':(24,1993,0),'Víctor Ruiz':(20,1989,0),'Çağlar Söyüncü':(36,1996,1),'Noa Lang':(32,1999,0),'Sacha Boey':(24,2000,0),'Yáser Asprilla':(18,2003,0),'Sam Adekugbe':(18,1995,0)})
EKLE={'kg-13':['Baltazar'],'kg-148':['Billy Minter',"Taffy O'Callaghan",'John Duncan'],'kg-583':['Dominique Rocheteau'],
'hf-terim':['João Batista|Batista','Robert Špehar','Felipe'],'hf-rijkaard':['Demetrio Albertini','Pedro'],'hf-cruyff':['Thomas Christiansen'],'hf-wenger':['Paul Merson','John Hartson'],
'kd-vil06':['Guillermo Franco|Guille Franco'],'kd-int98':['Paulo Sousa','Francesco Colonnese'],'kd-ts11':['Onur Kıvrak|Onur Recep Kıvrak','Giray Kaçar','Piotr Brożek'],'kd-bjk09':['Yusuf Şimşek'],'kd-gs06':['Emre Aşık','Cihan Haspolatlı'],'kd-gs02':['João Batista|Batista','Radu Niculescu'],
'tr-rom':['Gabriel Batistuta','Antonio Cassano'],'tr-bvb':['Márcio Amoroso|Amoroso'],'tr-s-rom':['Emerson'],
'kr-gs':['Noa Lang','Sacha Boey','Yáser Asprilla','Sam Adekugbe','Fábio Pinto'],'kr-fb':['Çağlar Söyüncü','Rade Krunić','Sidiki Chérif'],'kr-bjk':['Víctor Ruiz','Kristjan Asllani','Devis Vásquez'],'kr-che':['George Weah']}
CIK={'kg-131':['Patricio Toranzo','Joan Gamper','Udo Steinberg','Luis de Ossó','Raphinha'],'kg-418':['Jesús Alonso Fernández'],'kg-13':['Miguel San Román'],'kg-11':['Yaya Sanogo'],'kg-5':['Christian Abbiati'],'kg-46':['Carlo Ceresoli'],'kg-506':['Umberto Pennano'],
'kg-6195':['Gennaro Iezzo','Ottavio Bugatti','Claudio Bandoni','Antonio Marietti','Vittorio Mosele','Vittorio Pelvi','Claudio Garella'],'kg-27':['Joshua Kimmich'],'kg-583':['Lindsey Heaps','Curtis Alexander'],
'kd-rm02':['Elvir Baljić','Júlio César','Tote','Alberto Rivera','Álvaro Benito'],'kd-lev02':['Robson Ponte','Tom Starke'],'kd-bay01':['Philipp Bönig'],'kd-bvb11':['Florian Kringe'],'kd-val04':['Gonzalo de los Santos'],'kd-bjk09':['Pascal Nouma'],'kd-bjk17':['Pascal Nouma'],'kd-int98':['Matteo Ferrari'],
'kr-mu':['William Prunier'],'kr-fb':['Alper Akıcı']}
TZ2="Tüm zamanlar, 2025–26 sonuna kadar, yalnızca lig golleri"
NOT_={i:TZ2 for i in SEC if i[:3]=='kg-'}
NOT_['kg-131']=TZ2+' (lig kurulmadan önce Katalonya Şampiyonası)'
NOT_.update({i:"Tüm zamanlar, 2026 yazına kadar. Sonradan satın alınanlar da sayılır" for i in SEC if i[:3]=='kr-'})

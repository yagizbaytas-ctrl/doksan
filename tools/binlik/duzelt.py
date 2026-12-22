# Veriden çıkan kümelere elle düzeltme. EKLE: eksik bilinenler (ad|takma ad) · CIK: yanlışlar · AD: kimliğe elle ad
# ATLA: zayıf ya da bankada benzeri olan kümeler · NIS: ilk üçü herkesin bilmediği (Niş) sorular · NOT_: değişen açıklama
TZ="Tüm zamanlar · 2026'ya kadar"
AD={'6887':'Ronaldo Guiaro','Q313741':'','Q708079':'','Q443684':''}
AD={k:v for k,v in AD.items() if v}
EKLE={
'ta-8198-985':['Phil Jones','Antony','Alejandro Garnacho','Juan Mata','Eric Bailly','Dean Henderson','Ben Foster','Federico Macheda','Dong Fangzhuo','Hannibal Mejbri','Amad Diallo','Manucho','Rodrigo Possebon','Chris Eagles','Fraizer Campbell','Danny Simpson','Zoran Tošić','Ricardo López Felipe','Tom Heaton','Shola Shoretire','Axel Tuanzebe','Facundo Pellistri'],
'ta-3373-131':['Rüştü Reçber','Demetrio Albertini','José Manuel Pinto','Albert Jorquera','Marc Crosas','Sergio García','Pedro','Víctor Sánchez'],
'ta-3207-11':['Junichi Inamoto','Richard Wright','David Bentley','Armand Traoré','Fabrice Muamba','Arturo Lupoli','Sebastian Larsson','Rami Shaaban','Mart Poom','Kerrea Gilbert','Yossi Benayoun','Park Chu-young','Ignasi Miquel','Nico Yennaris','Jack Wilshere','Aaron Ramsey','Gervinho','Mikel Arteta','Per Mertesacker','Laurent Koscielny','Thomas Vermaelen','Bacary Sagna','Wojciech Szczęsny','Łukasz Fabiański','Alex Oxlade-Chamberlain','Andrey Arşavin','Kieran Gibbs','Sébastien Squillaci','Francis Coquelin','Marouane Chamakh','André Santos','Carl Jenkinson','Moritz Volz','Paolo Vernazza','Stathis Tavlaridis','Ryan Smith'],
'ta-3924-631':['Mohamed Salah','Ricardo Quaresma','Juan Cuadrado','Maniche','Adrian Mutu','Celestine Babayaro','Nathan Aké','Ruben Loftus-Cheek','Andreas Christensen','Dominic Solanke','Miroslav Stoch','Fabio Borini','Patrick van Aanholt','Jeffrey Bruma','Ross Turnbull','Mineiro','Mark Schwarzer','Nuno Morais','Scott Sinclair','Lucas Piazón','Michael Mancienne','Daniel Sturridge','Joe Cole'],
'ta-861410-418':['Toni Kroos','Nico Paz','Kepa Arrizabalaga','Jesús Vallejo','Álvaro Rodríguez','Víctor Muñoz','Bernardo Silva','Ibrahima Konaté','Marc Cucurella','Denzel Dumfries','Yan Diomande','Jacobo Ramón','Chema Andrés'],
'ta-126414-46':['Juan Cuadrado','Andrea Ranocchia','Felipe Caicedo','Aleksandar Kolarov','Ionuț Radu','Emil Audero','Dalbert','Andy Diouf','Tomás Palacios','John Stones','Curtis Jones','Djed Spence','Valentín Carboni','Martín Satriano','Alex Cordaz'],
'eu-kk-29-985':['Peter Beardsley'],
'ct-bay':['Zvjezdan Misimović'],
'ta-8198-18544':['João Félix','Kingsley Coman','Iñigo Martínez','Samu Costa','Angelo Gabriel','Gonzalo Martínez|Pity Martínez','Nawaf Al-Aqidi','Sultan Al-Ghannam','Abdulrahman Ghareeb','Abdullah Al-Khaibari','Ali Lajami','Sami Al-Najei','Ayman Yahya','Abdulelah Al-Amri','Abdullah Al-Hamdan'],
'ta-21369-13':['Antoine Griezmann','Mario Mandžukić','Fernando Torres','Jan Oblak','José María Giménez','Saúl Ñíguez|Saúl','Raúl Jiménez','Emre Belözoğlu','Guilherme Siqueira','Miguel Ángel Moyà','Cristian Ansaldi','Sergio Asenjo','Lucas Hernández','Daniel Aranzubia'],
'ta-845654-506':['Paul Pogba','Zeki Çelik','Guglielmo Vicario','Kerim Alajbegović','Pape Matar Sarr','Nick Woltemade','Jhon Lucumí','Jeff Ekhator','Kamil Grabara','Carlo Pinsoglio','Hans Nicolussi Caviglia','Facundo González','Mattia De Sciglio'],
'lu-ES1-eng':['Stan Collymore','Dalian Atkinson','Kevin Richardson','Mark Draper'],
'lu-L1-eng':['Ethan Nwaneri','Carney Chukwuemeka','Michael Mancienne'],
'eu-kk-244-583':["Modeste M'Bami","Bruno N'Gotty"],
'sm-pl-es':['Richard Witschge'],
'sm-pl-it':['Maniche','Fikayo Tomori'],
'sm-es-it':['Mark van Bommel','Antonio Cassano','Demetrio Albertini','Michael Laudrup','Luis Suárez Miramontes','Luis del Sol'],
'sm-pl-de':['Kevin Keegan'],
'sm-es-de':['Paul Breitner','Günter Netzer','Uli Stielike'],
'sm-3lig':['Mark van Bommel'],
'sm-tr2':['Yusuf Şimşek'],
'sm-tr-b5':['Toni Schumacher|Harald Schumacher'],
'sm-cl3':['Francisco Gento|Paco Gento|Gento','Alfredo Di Stéfano','Ferenc Puskás','José Santamaría','Héctor Rial','Raymond Kopa','Marquitos','Rafael Lesmes','José María Zárraga','Juan Alonso','Joseíto','Enrique Mateos','Juan Santisteban','Rogelio Domínguez',
 'Johan Cruyff','Johan Neeskens','Ruud Krol','Piet Keizer','Arie Haan','Wim Suurbier','Barry Hulshoff','Sjaak Swart','Gerrie Mühren','Heinz Stuy','Horst Blankenburg',
 'Franz Beckenbauer','Gerd Müller','Sepp Maier','Uli Hoeneß','Georg Schwarzenbeck|Katsche Schwarzenbeck|Hans-Georg Schwarzenbeck','Franz Roth','Jupp Kapellmann','Conny Torstensson','Johnny Hansen',
 'Phil Neal','Ray Kennedy','Alan Hansen','Kenny Dalglish','Graeme Souness','Ray Clemence','Phil Thompson','Terry McDermott','Jimmy Case','Steve Heighway',
 'Franco Baresi','Mauro Tassotti','Roberto Donadoni','Filippo Galli','Frank Rijkaard'],
'sm-it2':['Ciro Ferrara','Pietro Vierchowod','Fernando De Napoli','José Altafini','Fabio Capello','Enrico Albertosi','Angelo Domenghini','Roberto Boninsegna','Aldo Serena','Pietro Fanna','Sandro Salvadore','Sergio Gori','Lorenzo Buffon'],
'sm-es2':['Bernd Schuster','Evaristo de Macedo|Evaristo','Justo Tejada','Josep Samitier'],
'tr-s-aja':['Wesley Sneijder'],'tr-s-val':['Gaizka Mendieta'],'tr-bvb':['Márcio Amoroso|Amoroso'],
'dg-sur':['Aron Winter','Regi Blinker','Stanley Menzo','Ulrich van Gobbel','Ken Monkou','Henk Fräser','Marciano Vink','Mark de Vries','Clyde Wijnhard','Humphrey Mijnals'],
'dm-sui':['Taulant Xhaka','Migjen Basha','Amir Abrashi','Izet Hajrović','Frédéric Veseli','Shkëlzen Gashi','Joël Kiassumbua','Mirlind Kryeziu','Berkan Kutlu'],
'dm-afr':['Eusébio','Steve Mandanda','Nani','Emmanuel Olisadebe','Just Fontaine','Jean Tigana','Claudio Gentile','Basile Boli','Rui Jordão','Mário Coluna','Hilário da Conceição|Hilário','Mbo Mpenza','Jorge Cadete','Youssoufa Moukoko','Éder','Wilfried Zaha','Amadou Onana','Toti Gomes','Oceano da Cruz|Oceano','Rachid Mekhloufi','Mustapha Zitouni','Larbi Benbarek','Nathaniel Chalobah','Dimitri Oberlin'],
'dg-liverpool':['Robbie Fowler','Steve McManaman','Rickie Lambert','Joey Barton','Francis Jeffers','Ian Callaghan','Terry McDermott','Jimmy Case','Steve McMahon','Peter Reid','Dixie Dean','Joe Royle','Colin Harvey','David Fairclough','David Nugent','Jay Spearing','Jon Flanagan','John Lundstram','Gary Ablett','Mike Marsh','Lee Trundle'],
'dg-manchester':['Nobby Stiles','Geoff Hurst','Alan Ball','Nat Lofthouse','Tommy Lawton','Roger Byrne','Eddie Colman',"Nico O'Reilly",'Ravel Morrison','Tosin Adarabioyo','Brandon Williams','Peter Barnes','Mike Doyle','Will Keane','Paul Stewart','Paul Lake','David White','Andy Hinchcliffe','Earl Barrett','Ronnie Wallwork','Tom Ince','Kyle Bartley','Mark Robins'],
'dg-roma':['Agostino Di Bartolomei','Matteo Cancellieri','Federico Macheda','Michael Folorunsho','Christian Terlizzi','Alessandro Murgia','Giovanni Leoni'],
'dg-napoli':['Vincenzo Montella','Francesco Pio Esposito|Pio Esposito','Salvatore Esposito','Pasquale Mazzocchi','Roberto Insigne','Daniele Verde','Gennaro Tutino','Alfredo Donnarumma','Antonio Donnarumma','Gennaro Iezzo','Mauro Esposito','Raffaele Longo'],
'dg-milano':['Daniel Maldini','Francesco Camarda','Aleksandar Stanković','Filip Stanković'],
'dg-munih':['Diego Contento','Berkant Göktan','Moritz Leitner','Thomas Broich','Tarık Çamdal','Barbaros Barut','Koray Altınay','Furkan Özçal'],
'dg-rotterdam':['Coen Moulijn','Brian Pinas','Doğucan Haspolat','Halil Dervişoğlu','Said Boutahar','Marvin Emnes'],
'dg-ankara':['Erdal Keser' ][:0],
'dg-trabzon':['Şenol Güneş','Hami Mandıralı','Ali Kemal Denizci','Necati Özçağlayan','Turgay Semercioğlu','Lemi Çelik','Hayrullah Bilazer','Macit Güven','Cemil Usta','Güngör Şahinkaya'],
'dg-bursa':['Burak Kapacak','Serkan Kurtuluş'],
'dg-0502':['Gheorghe Hagi','Cesare Maldini','Billy Sharp'],
'dg-abidjan':['Cheick Doukouré','Ghislain Konan','Jores Okore','Serge Dié','Blaise Kouassi','Olivier Tébily','Marco Zoro'],
}
CIK={
'ta-8198-985':['Luke Chadwick','Tom Cleverley'],
'ta-3373-131':['Cesc Fàbregas','Rodri','Sergio Rodríguez','Júnior Izaguirre','Juan Román Riquelme','Fábio Rochemback'],
'ta-3207-11':['Nicklas Bendtner','Carlos Vela','Samir Nasri','Eduardo','Mikaël Silvestre','Joel Campbell','Christopher Wreh'],
'ck-ita3':['Savino Bellini'],
'ck-big6':['John Gidman','Alf Hanson'],
'sm-pl-es':['Jordi Cruyff','Quinton Fortune'],'sm-cl3':['Alberto Rivera','Álvaro Benito'],'sm-tr-b5':['Elvir Baljić','Stephen Appiah'],'dm-afr':['Sean Dundee','Edgar'],
'ct-bay':['Barbaros Barut'],'eu-kk-141-244':['Bartuğ Elmaz'],'dg-liverpool':['Ron Atkinson','Joe Fagan'],'dg-roma':['Andrea Stramaccioni'],'dg-trabzon':[],
}
S1='Tüm zamanlar · o sezon en az bir maç oynamış'
JUV=" · Juventus'un geri alınan 2005 şampiyonluğu dahil"
NOT_={'ta-197838-1003':'2012–2025 · aynı dönemde takımda olmak yeterli','ta-8198-18544':"2023'ten bugüne · aynı dönemde takımda olmak yeterli",'ta-21369-13':'2011–2015 · aynı dönemde takımda olmak yeterli','ta-845654-506':"2023'ten bugüne · aynı dönemde takımda olmak yeterli",'ta-8198-985':'2003–2009 ve 2021–2022 · aynı dönemde takımda olmak yeterli','ta-3373-131':'2003–2008 · aynı dönemde takımda olmak yeterli','ta-3207-11':"1999–2007 ve 2012'deki kiralık dönemi · aynı dönemde takımda olmak yeterli",'ta-3924-631':'2004–2012 ve 2014–2015 · aynı dönemde takımda olmak yeterli',
'ta-861410-418':"2023'ten bugüne · aynı dönemde takımda olmak yeterli",'ta-126414-46':"2021'den bugüne · aynı dönemde takımda olmak yeterli",'sm-pl-es':S1,'sm-pl-it':S1,'sm-es-it':S1+JUV,'sm-pl-de':S1,'sm-es-de':S1,'sm-3lig':S1,'sm-it2':S1+JUV,'sm-es2':S1,'sm-tr-b5':S1,'sm-cl3':"Tüm zamanlar · 2026'ya kadar · Şampiyon Kulüpler Kupası dahil",
'dg-0502':'Tüm zamanlar · üst düzey liglerde uzun süre oynamış'}
SORU_={'ta-197838-1003':"Jamie Vardy'nin Leicester City'den bir takım arkadaşı",'ta-8198-18544':"Cristiano Ronaldo'nun Al-Nassr'dan bir takım arkadaşı",'ta-21369-13':"Arda Turan'ın Atlético Madrid'den bir takım arkadaşı",'ta-845654-506':"Kenan Yıldız'ın Juventus'tan bir takım arkadaşı",'ta-8198-985':"Cristiano Ronaldo'nun Manchester United'dan bir takım arkadaşı",'ta-3373-131':"Ronaldinho'nun Barcelona'dan bir takım arkadaşı",'ta-3207-11':"Thierry Henry'nin Arsenal'den bir takım arkadaşı",
'ta-3924-631':"Didier Drogba'nın Chelsea'den bir takım arkadaşı",'ta-861410-418':"Arda Güler'in Real Madrid'den bir takım arkadaşı",'ta-126414-46':"Hakan Çalhanoğlu'nun Inter'den bir takım arkadaşı",'sm-cl3':"Avrupa'nın en büyük kupasını en az 3 kez kazanmış bir futbolcu"}
# 1000 sorunun veriden gelen 35'i; üretilen öteki kümeler (tekrar, eksik ya da sıkıcı) alınmaz
SEC="""ck-ita3 ck-big6 ck-dort ck-dev4 sm-pl-es sm-pl-it sm-es-it sm-3lig sm-pl2 sm-tr-b5 sm-cl3 tr-mv100 tr-mvtur tr-suudi23
ta-8198-985 ta-3373-131 ta-3207-11 ta-3924-631 ta-861410-418 ta-126414-46 ct-bar ct-mil ct-liv ct-che
eu-kk-610-131 eu-kk-430-506 eu-kk-244-583 eu-kk-29-985 eu-kk-416-506 eu-kk-418-1049 eu-kk-762-31 eu-kk-162-418 eu-kk-631-583 eu-kk-36-244 eu-kk-141-610""".split()
# 5'ten az cevaplı soruların yerine geçenler: python3 tools/binlik/uret.py 2 → sorular/binlik-2.txt
SEC2="""tr-s-ben tr-s-por tr-s-aja tr-s-mon tr-s-bvb tr-s-spo tr-mil tr-int tr-new tr-nap tr-tot ct-int ct-ars ct-psg ct-bay
ta-197838-1003 ta-8198-18544 ta-845654-506 ta-21369-13 sm-pl-de sm-es-de sm-es2 sm-it2 lu-ES1-eng lu-L1-eng lu-TR1-net lu-TR1-por dg-0502 dg-napoli
eu-kk-610-985 eu-kk-610-5 eu-kk-244-631 eu-kk-244-11 eu-kk-162-131 eu-kk-162-985 eu-kk-383-131 eu-kk-294-418 eu-kk-294-583 eu-kk-720-631 eu-kk-720-418
eu-kk-371-31 eu-kk-1050-13 eu-kk-281-418 eu-kk-336-985 eu-kk-141-244 eu-kk-114-294 eu-kk-405-631 eu-kk-33-27 eu-kk-130-506""".split()
ATLA=[]
NIS=[]
PUAN={}
# yalnız adla eklenenlerin bilinirliği: (Wikipedia dil sayısı tahmini, doğum yılı, Türk mü)
SLN={'Albert Jorquera':(25,1979,0),'Dong Fangzhuo':(25,1985,0),'Fabrice Muamba':(40,1988,0),'Marc Crosas':(22,1988,0),'Mart Poom':(35,1972,0),'Paolo Vernazza':(8,1979,0),'Alan Ball':(38,1945,0),'Andy Hinchcliffe':(12,1969,0),'Arie Haan':(40,1948,0),'Barry Hulshoff':(28,1946,0),'Blaise Kouassi':(15,1975,0),'Brian Pinas':(8,1978,0),'Cemil Usta':(5,1951,1),'Cesare Maldini':(50,1932,0),'Coen Moulijn':(25,1937,0),'Colin Harvey':(14,1944,0),'Conny Torstensson':(22,1949,0),'David White':(9,1967,0),'Dixie Dean':(40,1907,0),'Earl Barrett':(12,1967,0),'Eddie Colman':(22,1936,0),'Enrico Albertosi':(35,1939,0),'Ferenc Puskás':(120,1927,0),'Filippo Galli':(22,1963,0),'Francesco Pio Esposito':(32,2005,0),'Francisco Gento':(65,1933,0),'Franco Baresi':(75,1960,0),'Franz Roth':(22,1946,0),'Gennaro Iezzo':(10,1973,0),'Geoff Hurst':(60,1941,0),'Gerd Müller':(115,1945,0),'Güngör Şahinkaya':(4,1954,1),'Heinz Stuy':(18,1945,0),'Henk Fräser':(18,1966,0),'Hilário da Conceição':(24,1939,0),'Horst Blankenburg':(20,1947,0),'Humphrey Mijnals':(16,1930,0),'Héctor Rial':(32,1928,0),'Jean Tigana':(48,1955,0),'Joe Royle':(20,1949,0),'Johnny Hansen':(16,1943,0),'Joseíto':(20,1926,0),'José María Zárraga':(26,1930,0),'Joël Kiassumbua':(12,1992,0),'Juan Alonso':(22,1927,0),'Juan Santisteban':(24,1936,0),'Jupp Kapellmann':(22,1949,0),'Just Fontaine':(80,1933,0),'Lee Trundle':(9,1976,0),'Lemi Çelik':(6,1966,1),'Macit Güven':(3,1968,1),'Mark Robins':(14,1969,0),'Mark de Vries':(10,1975,0),'Marquitos':(24,1933,0),'Mike Doyle':(10,1946,0),'Mustapha Zitouni':(18,1928,0),'Mário Coluna':(42,1935,0),'Nat Lofthouse':(32,1925,0),'Necati Özçağlayan':(5,1953,1),'Nobby Stiles':(42,1942,0),'Oceano da Cruz':(20,1962,0),'Paul Lake':(8,1968,0),'Peter Reid':(28,1956,0),'Rachid Mekhloufi':(30,1936,0),'Rafael Lesmes':(24,1926,0),'Raffaele Longo':(8,1977,0),'Roberto Donadoni':(52,1963,0),'Roger Byrne':(28,1929,0),'Ronnie Wallwork':(9,1977,0),'Rui Jordão':(30,1952,0),'Sepp Maier':(65,1944,0),'Shkëlzen Gashi':(18,1988,0),'Sjaak Swart':(28,1938,0),'Stanley Menzo':(26,1963,0),'Steve Heighway':(22,1947,0),'Thomas Broich':(18,1981,0),'Toti Gomes':(20,1999,0),'Turgay Semercioğlu':(6,1954,1),'Uli Hoeneß':(65,1952,0),'Wim Suurbier':(35,1945,0)}

#!/usr/bin/env python3
"""Transfermarkt veri setinden ikinci tur soru tipleri (2012–2026):
  dg-  doğduğu şehir · dm-  doğduğu ülkeden başka bir ülkenin millisi · by-  boy · ys-  yaş
  tr-  bonservis rekorları · ek-  eski kulübüne gol · lg-  çok lig/çok kulüp · mv-  mevkiye göre · lu-  lig × uyruk

Kullanım:  python3 -I tm_yeni.py <veri_klasörü> <çıktı.txt>
"""
import ast, math, re, sys
from pathlib import Path
import pandas as pd

D = Path(sys.argv[1]); OUT = Path(sys.argv[2])
P = pd.read_csv(D / 'players.csv.gz')
G = pd.read_csv(D / 'games.csv.gz', usecols=['game_id', 'competition_id', 'season', 'round', 'home_club_id', 'away_club_id'])
A = pd.read_csv(D / 'appearances.csv.gz', usecols=['game_id', 'player_id', 'player_club_id', 'date', 'goals', 'assists', 'minutes_played'])
A = A[A.minutes_played > 0].merge(G, on='game_id')
T = pd.read_csv(D / 'transfers.csv.gz')

P = P.set_index('player_id')
P['mv'] = P.highest_market_value_in_eur.fillna(0) / 1e6
P['dogum'] = pd.to_datetime(P.date_of_birth, errors='coerce')
_src = (Path(__file__).parent / 'tm_sorular.py').read_text(encoding='utf-8')
TR_DUZELT = ast.literal_eval(re.search(r'TR_DUZELT = (\{.*?\})\n', _src, re.S).group(1))
TR_DUZELT.update({'Dzeko': 'Džeko', 'Inler': 'İnler', 'Baris Alici': 'Barış Alıcı', 'Baris Atik': 'Barış Atik', 'Cagdas Atan': 'Çağdaş Atan',
    'Cenk Ahmet Alkilic': 'Cenk Ahmet Alkılıç', 'Erkan Taskiran': 'Erkan Taşkıran', 'Ibrahim Akin': 'İbrahim Akın', 'Ibrahim Öztürk': 'İbrahim Öztürk',
    'Kadir Keles': 'Kadir Keleş', 'Mahir Saglik': 'Mahir Sağlık', 'Mevlüt Erdinc': 'Mevlüt Erdinç', 'Necati Ates': 'Necati Ateş', 'Olcan Adin': 'Olcan Adın',
    'Orhan Ovacikli': 'Orhan Ovacıklı', 'Sakib Aytac': 'Sakıb Aytaç', 'Sedat Agcay': 'Sedat Ağçay', 'Semih Sentürk': 'Semih Şentürk', 'Uğur Ucar': 'Uğur Uçar',
    'Yalcin Ayhan': 'Yalçın Ayhan', 'Yekta Kurtulus': 'Yekta Kurtuluş', 'Yiğit Gökoglan': 'Yiğit Gökoğlan', 'Yiğit Incedemir': 'Yiğit İncedemir',
    'Ömer Sismanoglu': 'Ömer Şişmanoğlu', 'Özer Hurmaci': 'Özer Hurmacı', 'Özgür Ileri': 'Özgür İleri', 'İsmail Haktan Odabasi': 'İsmail Haktan Odabaşı',
    'Ibrahimović': 'İbrahimović'})
def ad(name):
    s = str(name)
    for k, v in TR_DUZELT.items():
        s = ' '.join(v if w == k else w for w in s.split(' ')) if ' ' not in k else s.replace(k, v)
    return s
isim = P.name.str.replace(r'[\u200b-\u200f\u202a-\u202e\ufeff]', '', regex=True).str.strip().map(ad)
TAKMA = {'Vinicius Junior': 'Vinícius Júnior|vinicius|vini|vini jr', 'Neymar': 'Neymar|neymar jr',
         'Cristiano Ronaldo': 'Cristiano Ronaldo|cr7|ronaldo', 'Kevin De Bruyne': 'Kevin De Bruyne|kdb', 'Jordan': 'Jordan Pefok|jordan siebatcheu|siebatcheu',
         'Zlatan İbrahimović': 'Zlatan İbrahimović|ibra', 'Gabriel': 'Gabriel Magalhães|gabriel', 'Emerson': 'Emerson Palmieri|emerson'}
mac = A.groupby('player_id').size()

SORULAR = []
def soru(id_, q, n, ag, mn=4, mx=70):
    """ag: player_id -> ağırlık; bilinirlik = piyasa değeri^0,6 × ağırlık"""
    by = {}
    for p, a in ag.items():
        if p in isim.index and isinstance(isim[p], str):
            by[isim[p]] = by.get(isim[p], 0) + (1 + P.mv.get(p, 0)) ** 0.6 * a
    if not mn <= len(by) <= mx:
        print(f'  atlandı {id_}: {len(by)} cevap', file=sys.stderr); return
    w = {k: v ** 1.7 for k, v in by.items()}; S = sum(w.values())
    r = {k: 33.3 * math.log10(S / max(v, 1e-9)) for k, v in w.items()}
    # Uzun listede en kolay cevap bile 30–40 puan çıkıyordu: en kolayı 14'e çek, en zoru listenin uzunluğuna göre yukarı aç
    lo, hi = min(r.values()), max(r.values())
    if lo > 18:
        yhi = max(min(hi, 100), min(96, 60 + 1.5 * len(r)))
        r = {k: 14 + (v - lo) / max(hi - lo, 1e-9) * (yhi - 14) for k, v in r.items()}
    SORULAR.append((id_, q, n, {k: min(100, max(10, round(v))) for k, v in r.items()}))
ay = lambda s, us=0.3: ((1 + s) ** us).to_dict()

# 1) Doğduğu şehir
SEHIR = [('Paris', ['Paris'], "Paris'te", 20), ('Londra', ['London'], "Londra'da", 30), ('São Paulo', ['São Paulo'], "São Paulo'da", 15),
         ('Rio', ['Rio de Janeiro'], "Rio de Janeiro'da", 12), ('Buenos Aires', ['Buenos Aires'], "Buenos Aires'te", 15),
         ('Amsterdam', ['Amsterdam'], "Amsterdam'da", 10), ('Berlin', ['Berlin'], "Berlin'de", 8), ('Rosario', ['Rosario'], "Rosario'da", 5),
         ('İstanbul', ['Istanbul', 'İstanbul'], "İstanbul'da", 3), ('İzmir', ['Izmir', 'İzmir'], "İzmir'de", 1), ('Madrid', ['Madrid'], "Madrid'de", 12),
         ('Barselona', ['Barcelona'], "Barselona'da", 6), ('Lizbon', ['Lisboa', 'Lisbon'], "Lizbon'da", 12), ('Marsilya', ['Marseille'], "Marsilya'da", 5),
         ('Montevideo', ['Montevideo'], "Montevideo'da", 10)]
P['sehir'] = P.city_of_birth.astype(str).str.strip()
ULKE = {'Rosario': 'Argentina', 'Buenos Aires': 'Argentina', 'Montevideo': 'Uruguay', 'São Paulo': 'Brazil', 'Rio': 'Brazil', 'Londra': 'England', 'Paris': 'France',
        'Amsterdam': 'Netherlands', 'Berlin': 'Germany', 'İstanbul': 'Türkiye|Turkey', 'İzmir': 'Türkiye|Turkey', 'Madrid': 'Spain', 'Barselona': 'Spain', 'Lizbon': 'Portugal', 'Marsilya': 'France'}
for k, v, hal, esik in SEHIR:   # aynı adlı başka şehirler (Uruguay'daki Rosario gibi) karışmasın
    x = P[P.sehir.isin(v) & (P.mv >= esik) & P.country_of_birth.astype(str).str.contains(ULKE[k])]
    soru('dg-' + re.sub(r'\W+', '', k.lower().replace('ı', 'i').replace('i̇', 'i').replace('ã', 'a')), f'{hal} doğmuş bir futbolcu',
         f'2012 sonrası oynamış · piyasa değeri en az {esik} milyon € olmuş', ay(mac.reindex(x.index).fillna(0)))

MILLI = {'Mohamed Sissoko', 'Marouane Chamakh', 'Moussa Sow', 'Christopher Samba', 'Gonzalo Higuaín', 'Demba Ba', 'Medhi Benatia', 'Adrien Silva', 'Sofiane Feghouli',
         'Salif Sané', 'Faouzi Ghoulam', 'Moussa Marega', 'Ivan Klasnic', 'Hamit Altintop', 'Zvjezdan Misimovic', 'Kevin-Prince Boateng', 'Nuri Sahin', 'Martin Harnik',
         'Ömer Toprak', 'Roberto Soriano', 'Joel Matip', 'Gökhan Töre', 'Yunus Mallı', 'John Brooks', 'Mounir El Hamdaoui', 'Moubarak Boussoufa', 'Oğuzhan Özyakup',
         'Simone Perrotta', 'Steven Fletcher', 'Matt Ritchie', 'Kevin Kuranyi', 'Cacau', 'Amauri', 'Thiago Motta', 'Liedson', 'Pepe', 'Eduardo', 'Éder', 'Diego Costa',
         'Sammir', 'Guilherme', 'Marlos', 'Mário Fernandes', 'Rodrigo', 'Valdo', 'Pedro Obiang', 'Benson Manuel'}
# 2) Bir ülkede doğup başka ülkenin millisi olanlar
for u, hal, kod, esik in [('France', "Fransa'da", 'fra', 20), ('Germany', "Almanya'da", 'ger', 10), ('Netherlands', "Hollanda'da", 'ned', 7),
                    ('England', "İngiltere'de", 'eng', 12), ('Brazil', "Brezilya'da", 'bra', 8), ('Spain', "İspanya'da", 'spa', 5), ('Belgium', "Belçika'da", 'bel', 6)]:
    x = P[(P.country_of_birth == u) & (P.country_of_citizenship != u) & P.country_of_citizenship.notna() & (P.mv >= esik)]
    bos = x[x.international_caps.isna()]   # milli maç sayısı veride yok: elle bakılmış olanlar alınır
    print(kod, 'milli maçı boş:', [f'{a} ({b})' for a, b in zip(bos.name, bos.country_of_citizenship)], file=sys.stderr)
    x = x[(x.international_caps >= 3) | x.name.isin(MILLI)]
    soru('dm-' + kod, f'{hal} doğmuş ama başka bir ülkenin milli takımında oynamış bir futbolcu',
         f'2012 sonrası oynamış · piyasa değeri en az {esik} milyon € olmuş', ay(mac.reindex(x.index).fillna(0)))

# 3) Boy (kaynaktaki hatalı küçük değerler dışarıda)
x = P[(P.height_in_cm >= 200) & (P.mv >= 2.5)]
soru('by-uzun', 'Boyu 2 metre ya da daha uzun olan bir futbolcu', '2012 sonrası oynamış', ay(mac.reindex(x.index).fillna(0)))
x = P[P.height_in_cm.between(155, 166) & (P.mv >= 8)]
soru('by-kisa', 'Boyu 1,66 ya da daha kısa olan bir futbolcu', '2012 sonrası oynamış · Transfermarkt boyu', ay(mac.reindex(x.index).fillna(0)))

# 4) Yaş
A['yas'] = (pd.to_datetime(A.date) - A.player_id.map(P.dogum)).dt.days / 365.2425
BES = {'GB1': 'Premier Lig', 'ES1': 'La Liga', 'IT1': 'Serie A', 'L1': 'Bundesliga', 'FR1': 'Ligue 1'}
g = A[A.goals > 0]
soru('ys-cl18', "18 yaşına basmadan Şampiyonlar Ligi'nde gol atmış bir futbolcu", '2012–2026', ay(g[(g.competition_id == 'CL') & (g.yas < 18)].groupby('player_id').goals.sum()))
0 and soru('ys-cl19', "19 yaşına basmadan Şampiyonlar Ligi'nde gol atmış bir futbolcu", '2012–2026', ay(g[(g.competition_id == 'CL') & (g.yas < 19)].groupby('player_id').goals.sum()))
soru('ys-cl35', "35 yaşını doldurduktan sonra Şampiyonlar Ligi'nde gol atmış bir futbolcu", '2012–2026', ay(g[(g.competition_id == 'CL') & (g.yas >= 35)].groupby('player_id').goals.sum()))
soru('ys-pl18', "18 yaşına basmadan Premier Lig'de gol atmış bir futbolcu", '2012–2026', ay(g[(g.competition_id == 'GB1') & (g.yas < 18)].groupby('player_id').goals.sum()))
soru('ys-40', "40 yaşından sonra Avrupa'nın 5 büyük liginde forma giymiş bir futbolcu", '2012–2026', ay(A[A.competition_id.isin(BES) & (A.yas >= 40)].groupby('player_id').size()))
soru('ys-tr38', "38 yaşından sonra Süper Lig'de forma giymiş bir futbolcu", '2012–2026', ay(A[(A.competition_id == 'TR1') & (A.yas >= 38)].groupby('player_id').size()))

# 5) Bonservis (veri 2025 yazına kadar tam)
T = T[(T.transfer_date >= '2012-06-01') & (T.transfer_date <= '2025-09-15') & (T.transfer_fee > 0)]
# Veri setinde emekli oyuncuların transferleri yok: bilinen büyük transferler elle (milyon €)
EK = [('Gareth Bale', 418, 101), ('Eden Hazard', 418, 115), ('Mesut Özil', 11, 47), ('Gonzalo Higuaín', 506, 90), ('Jackson Martínez', 13, 35), ('Diego Costa', 13, 60),
      ('Javi Martínez', 27, 40), ('David Luiz', 583, 49.5), ('Jasper Cillessen', 1049, 35), ('Paulinho', 131, 40), ('Diogo Jota', 31, 44.7),
      ('Luka Modrić', 418, 35), ('Mateo Kovacic', 418, 38), ('Luis Suárez', 131, 81.7), ('André Gomes', 131, 37), ('Nélson Semedo', 131, 35.7),
      ('Ángel Di María', 985, 75), ('Anthony Martial', 985, 60), ('Raheem Sterling', 281, 63.7), ('Kevin De Bruyne', 281, 76), ('John Stones', 281, 55.6),
      ('Leroy Sané', 281, 52), ('Bernardo Silva', 281, 50), ('Benjamin Mendy', 281, 57.5), ('Kyle Walker', 281, 52.7), ('Christian Benteke', 31, 46.5),
      ('Sadio Mané', 31, 41.2), ('Mohamed Salah', 31, 42), ('Roberto Firmino', 31, 41), ('Granit Xhaka', 11, 45), ('Alexandre Lacazette', 11, 53),
      ('Pierre-Emerick Aubameyang', 11, 63.8), ('Ángel Di María', 583, 63), ('Paulo Dybala', 506, 40), ('Federico Bernardeschi', 506, 40), ('Douglas Costa', 506, 40),
      ('Mario Götze', 27, 37), ('Arturo Vidal', 27, 39.3), ('Renato Sanches', 27, 35), ('Mats Hummels', 27, 35), ('Corentin Tolisso', 27, 41.5), ('Douglas Costa', 27, 30),
      ('Antoine Griezmann', 13, 30), ('Kévin Gameiro', 13, 32), ('Vitolo', 13, 36), ('Edinson Cavani', 583, 64.5)]
for nm, kulup, bedel in EK:
    ids = P[P.name.str.replace(r'[\u200b-\u200f]', '', regex=True) == nm]; pid = ids.mv.idxmax() if len(ids) else None
    if pid is None: print('EK bulunamadı:', nm, file=sys.stderr); continue
    if not ((T.player_id == pid) & (T.to_club_id == kulup) & (T.transfer_fee >= bedel * 0.8e6)).any():
        T.loc[len(T) + 10**6] = {'player_id': pid, 'to_club_id': kulup, 'transfer_fee': bedel * 1e6, 'transfer_date': '2013-07-01'}; print('EK eklendi:', nm, ids.mv.max(), file=sys.stderr)
soru('tr-100', 'En az 100 milyon € bonservisle transfer olmuş bir futbolcu', "2012–2025 arası", (T[T.transfer_fee >= 100e6].groupby('player_id').transfer_fee.max() / 1e8).to_dict())
for c, q, kod, esik in [(418, "Real Madrid'in", 'rma', 35), (131, "Barcelona'nın", 'bar', 35), (631, "Chelsea'nin", 'che', 55), (985, "Manchester United'ın", 'mun', 50),
                   (281, "Manchester City'nin", 'mci', 50), (31, "Liverpool'un", 'liv', 40), (11, "Arsenal'in", 'ars', 45), (583, "PSG'nin", 'psg', 45),
                   (506, "Juventus'un", 'juv', 35), (27, "Bayern Münih'in", 'bay', 30), (13, "Atlético Madrid'in", 'atm', 30)]:
    x = T[(T.to_club_id == c) & (T.transfer_fee >= esik * 1e6)].groupby('player_id').transfer_fee.max() / 1e8
    soru('tr-' + kod, f"{q} en az {esik} milyon € bonservis ödediği bir futbolcu", "2012–2025 arası", (x + 0.3).to_dict())
poz = P.position
x = T[T.player_id.map(poz).eq('Goalkeeper') & (T.transfer_fee >= 20e6)].groupby('player_id').transfer_fee.max() / 1e8
soru('tr-kaleci', 'En az 20 milyon € bonservisle transfer olmuş bir kaleci', "2012–2025 arası", (x + 0.3).to_dict())
x = T[T.player_id.map(poz).eq('Defender') & (T.transfer_fee >= 55e6)].groupby('player_id').transfer_fee.max() / 1e8
soru('tr-defans', 'En az 55 milyon € bonservisle transfer olmuş bir defans oyuncusu', "2012–2025 arası", (x + 0.3).to_dict())

# 6) Eski kulübüne gol: önce o kulübün formasıyla oynamış (kayıtlı maç ya da kulüpten ayrılış transferi), sonra ona karşı gol
A['rakip'] = A.away_club_id.where(A.player_club_id == A.home_club_id, A.home_club_id)
g = A[(A.goals > 0)]
ilk = A.groupby(['player_id', 'player_club_id']).agg(ilk=('date', 'min'), n=('game_id', 'size')).reset_index()
for c, q in [(985, "Manchester United'a"), (631, "Chelsea'ye"), (31, "Liverpool'a"), (11, "Arsenal'e"), 
             (418, "Real Madrid'e"), (131, "Barcelona'ya"), (506, "Juventus'a"), (5, "Milan'a"), (46, "Inter'e"), 
             (16, "Borussia Dortmund'a"), (141, "Galatasaray'a"), (36, "Fenerbahçe'ye"), (114, "Beşiktaş'a"), (449, "Trabzonspor'a")]:
    e = ilk[(ilk.player_club_id == c) & (ilk.n >= 1)].set_index('player_id').ilk
    x = g[(g.rakip == c) & g.player_id.isin(e.index)]
    x = x[x.date > x.player_id.map(e)]
    soru(f'ek-{c}', f"Bir dönem formasını giydiği {q} sonradan gol atmış bir futbolcu", 'o kulüpte 2012 ya da sonrasında oynamış olmalı', ay(x.groupby('player_id').goals.sum(), 0.6))

# 7) Çok lig, çok kulüp
bl = A[A.competition_id.isin(BES)]
x = bl.groupby('player_id').competition_id.nunique()
soru('lg-4', "Avrupa'nın 5 büyük liginin en az 4'ünde forma giymiş bir futbolcu", 'İngiltere, İspanya, İtalya, Almanya, Fransa · 2012–2026', ay(mac.reindex(x[x >= 4].index), 0.3))
x = g[g.competition_id.isin(['GB1', 'ES1', 'IT1'])].groupby('player_id').competition_id.nunique()
soru('lg-3gol', "Premier Lig, La Liga ve Serie A'nın üçünde de gol atmış bir futbolcu", '2012–2026', ay(mac.reindex(x[x >= 3].index), 0.3))
x = g[g.competition_id == 'GB1'].groupby('player_id').player_club_id.nunique()
soru('lg-pl4', "Premier Lig'de en az 4 farklı kulüple gol atmış bir futbolcu", '2012–2026', ay(mac.reindex(x[x >= 4].index), 0.3))
x = g[g.competition_id == 'CL'].groupby('player_id').player_club_id.nunique()
0 and soru('lg-cl4', "Şampiyonlar Ligi'nde en az 4 farklı kulüple gol atmış bir futbolcu", '2012–2026', ay(mac.reindex(x[x >= 4].index), 0.3))
x = g[g.competition_id == 'TR1'].groupby('player_id').player_club_id.nunique()
soru('lg-tr5', "Süper Lig'de en az 5 farklı kulüple gol atmış bir futbolcu", '2012–2026', ay(mac.reindex(x[x >= 5].index), 0.3))

# 8) Mevki: gol atan defanslar, asist yapan kaleciler
A['poz'] = A.player_id.map(poz)
for lig, q, kod, esik in [('GB1', "Premier Lig'de", 'pl', 15), ('TR1', "Süper Lig'de", 'tr', 12)]:
    x = A[(A.competition_id == lig) & (A.poz == 'Defender')].groupby('player_id').goals.sum()
    soru('mv-def-' + kod, f'{q} en az {esik} gol atmış bir defans oyuncusu', '2012–2026', ay(x[x >= esik], 0.8))
for lig, q, kod in [('GB1', "Premier Lig'de", 'pl'), ('TR1', "Süper Lig'de", 'tr')]:
    x = A[(A.competition_id == lig) & (A.poz == 'Goalkeeper')].groupby('player_id').agg(a=('assists', 'sum'), g=('goals', 'sum'))
    soru('mv-gka-' + kod, f'{q} asist yapmış bir kaleci', '2012–2026', ay(x[x.a > 0].a, 0.8))
x = A[(A.poz == 'Goalkeeper') & (A.goals > 0) & A.competition_id.isin([*BES, 'TR1', 'CL', 'EL'])]
soru('mv-gkgol', "Avrupa'nın 5 büyük liginde, Süper Lig'de ya da Avrupa kupalarında gol atmış bir kaleci", '2012–2026', ay(x.groupby('player_id').goals.sum()))
x = A[A.competition_id.isin(BES)].groupby(['player_id', 'competition_id', 'season']).assists.sum()
soru('mv-15asist', "Avrupa'nın 5 büyük liginde tek sezonda en az 15 asist yapmış bir futbolcu", 'Transfermarkt sayımı · 2012–2026', ay(x[x >= 15].groupby('player_id').size() * 3))
x = A[(A.competition_id == 'CL')].groupby('player_id').goals.sum()
soru('mv-cl20', "Şampiyonlar Ligi'nde en az 20 gol atmış bir futbolcu", '2012–2026 arasındaki goller', ay(x[x >= 20], 0.8))

# 9) Lig × uyruk
for lig, q in [('GB1', "Premier Lig'de"), ('ES1', "La Liga'da"), ('IT1', "Serie A'da"), ('L1', "Bundesliga'da"), ('TR1', "Süper Lig'de")]:
    for u, uy, kod in {'GB1': [('Japan', 'Japon', 'jpn'), ('Korea, South', 'Güney Koreli', 'kor'), ('Egypt', 'Mısırlı', 'egy'), ('United States', 'Amerikalı', 'usa'), ('Norway', 'Norveçli', 'nor')],
                   'ES1': [('Morocco', 'Faslı', 'mar'), ('Turkey', 'Türk', 'tur')],
                   'IT1': [('Poland', 'Polonyalı', 'pol'), ('Albania', 'Arnavut', 'alb')],
                   'L1': [('Japan', 'Japon', 'jpn'), ('United States', 'Amerikalı', 'usa'), ('Turkey', 'Türk', 'tur')],
                   'TR1': [('Bosnia-Herzegovina', 'Bosna-Hersekli', 'bos'), ('Japan', 'Japon', 'jpn'), ('England', 'İngiliz', 'eng'), ('Italy', 'İtalyan', 'ita'), ('Argentina', 'Arjantinli', 'arg')]}[lig]:
        x = A[(A.competition_id == lig) & A.player_id.map(P.country_of_citizenship).isin([u, 'Türkiye' if u == 'Turkey' else u])].groupby('player_id').size()
        soru(f'lu-{lig}-{kod}', f'{q} forma giymiş bir {uy} futbolcu', '2012–2026', ay(x, 0.6))

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# Doksan · doğum yeri, yaş, boy, bonservis, eski kulübüne gol, mevki, lig × uyruk (Transfermarkt veri seti, dcaribou/transfermarkt-datasets)\n\n')
    for id_, q, n, r in SORULAR:
        f.write(f'## {id_} | {q} | {n}\n')
        for nm, sc in sorted(r.items(), key=lambda x: x[1]):
            f.write(f'{TAKMA.get(nm, nm)} = {sc}\n')
        f.write('\n')
print(f'{len(SORULAR)} soru → {OUT}')

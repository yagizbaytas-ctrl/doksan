#!/usr/bin/env python3
"""Transfermarkt veri setinden Fenerbahçe soruları (2012–2026, lig ve Avrupa maçları; Türkiye Kupası veri setinde yok).

Kullanım:  python3 -I tm_fb.py <veri_klasörü> <çıktı.txt>
"""
import sys
from pathlib import Path
# yükleme, Türkçe yazımlar ve puanlama tm_yeni.py ile ortak: soru üretmeye başlamadan önceki bölümü kullan
exec((Path(__file__).parent / 'tm_yeni.py').read_text(encoding='utf-8').split('# 1) Doğduğu şehir')[0])

FB = 36
def ekle(q, k, v):
    """Elle eklenen cevap: aynı oyuncu veriden de geldiyse tek satırda birleştir, kolay olan puanı al."""
    ad1 = k.split('|')[0]
    for var in [x for x in q if x.split('|')[0] == ad1]: v = min(v, q.pop(var))
    q[ad1] = v; TAKMA.setdefault(ad1, k)

G2 = pd.read_csv(D / 'games.csv.gz', usecols=['game_id', 'home_club_goals', 'away_club_goals', 'home_club_name', 'away_club_name'])
F = A[A.player_club_id == FB]
isim = isim.copy()
for pid, n in F[['player_id']].drop_duplicates().assign(n=lambda x: x.player_id.map(isim)).values:
    isim[pid] = {'Alex': 'Alex|alex de souza', 'Cristian': 'Cristian Baroni|cristian', 'Diego': 'Diego Ribas|diego', 'Fabiano': 'Fabiano Ribeiro|fabiano',
                 'Zanka': 'Zanka|mathias jorgensen|jorgensen', 'Ederson': 'Ederson', 'Talisca': 'Anderson Talisca|talisca', 'Souza': 'Josef de Souza|souza|josef',
                 'Selcuk Sahin': 'Selçuk Şahin', 'Volkan Sen': 'Volkan Şen', 'Bekir Irtegün': 'Bekir İrtegün', 'Mehmet Ekici': 'Mehmet Ekici',
                 'Orhan Sam': 'Orhan Şam', 'Lincoln': 'Lincoln Henrique|lincoln', 'Özgür Cek': 'Özgür Çek', 'Beykan Simsek': 'Beykan Şimşek',
                 'Oğuz Kagan Güctekin': 'Oğuz Kağan Güçtekin', 'Yigithan Güveli': 'Yiğithan Güveli', 'Ibrahim Serdar Aydın': 'İbrahim Serdar Aydın', 'Martin Skrtel': 'Martin Škrtel', 'Islam Slimani': 'İslam Slimani|islam slimani', 'Umut Nayir': 'Umut Nayır', 'Fatih Sanlitürk': 'Fatih Şanlıtürk', 'Samet Akaydin': 'Samet Akaydın', 'Ally Samatta': 'Mbwana Samatta|samatta', 'Carlos Kameni': 'Idriss Kameni|kameni', 'Raúl Meireles': 'Raul Meireles|meireles', 'Tolga Cigerci': 'Tolga Ciğerci', 'Baris Alici': 'Barış Alıcı',
                 'Miha Zajc': 'Miha Zajc', 'Emre Belözoglu': 'Emre Belözoğlu|emre', 'Mevlüt Erdinc': 'Mevlüt Erdinç', 'Semih Sentürk': 'Semih Şentürk',
                 'Sebastian Szymanski': 'Sebastian Szymański', 'Milos Krasic': 'Miloš Krasić', 'Lazar Markovic': 'Lazar Marković', 'Rade Krunic': 'Rade Krunić',
                 'Edin Dzeko': 'Edin Džeko', 'Oleksandr Karavaev': 'Oleksandr Karavayev', 'Dominik Livakovic': 'Dominik Livaković'}.get(n, n)
ilgi = F.groupby('player_id').size()   # kulüpte ne kadar oynadıysa o kadar bilinir
# kulüp içi bilinirlik: piyasa değeri az, forma sayısı çok ağırlıkta (soru() piyasa değerini 0,6 üssüyle çarpıyor, burada 0,2'ye indiriliyor)
ag = lambda s: {p: (1 + P.mv.get(p, 0)) ** -0.4 * ilgi.get(p, 1) ** 0.7 * (1 + v) ** 0.5 for p, v in s.items()}
N = "2012'den 2025–26 sonuna kadar · lig ve Avrupa maçları"

s = F.groupby('player_id').goals.sum()
soru('fbd-gol', 'Fenerbahçe formasıyla en az 15 gol atmış bir futbolcu', N, ag(s[s >= 15]))
soru('fbd-mac', 'Fenerbahçe formasıyla en az 80 maça çıkmış bir futbolcu', N, ag(ilgi[ilgi >= 80]))
s = F[F.goals >= 3].groupby('player_id').size()
soru('fbd-hat', 'Fenerbahçe formasıyla hat-trick yapmış bir futbolcu', N, ag(s))
s = F[(F.goals > 0) & ((F.home_club_id == 141) | (F.away_club_id == 141))].groupby('player_id').goals.sum()
soru('fbd-gs', "Fenerbahçe formasıyla Galatasaray'a gol atmış bir futbolcu", "2012'den 2025–26 sonuna kadar · lig maçları", ag(s))
yas = (pd.to_datetime(F.date) - F.player_id.map(P.dogum)).dt.days / 365.25
s = F[yas < 20].groupby('player_id').size()
soru('fbd-genc', "20 yaşına girmeden Fenerbahçe'de resmi maça çıkmış bir futbolcu", N, ag(s))
s = F[(F.season == 2023)].groupby('player_id').size()
soru('fbd-99', "Ligde 99 puan toplayıp şampiyon olamayan 2023–24 Fenerbahçe'sinden bir futbolcu", 'en az 3 maç', ag(s[s >= 3]))
s = F[(F.season == 2025)].groupby('player_id').size()
soru('fbd-26', '2025–26 sezonunda Fenerbahçe forması giymiş bir futbolcu', 'lig ve Avrupa maçları', ag(s))
s = F[(F.season == 2012) & F.competition_id.isin(['EL', 'CLQ', 'ELQ'])].groupby('player_id').size()
soru('fbd-13', "Avrupa Ligi'nde yarı final oynayan 2012–13 Fenerbahçe'sinden bir futbolcu", 'o sezon Avrupa maçlarında oynamış', ag(s))

# Premier Lig: veri 2012'den başlıyor, öncesi elle
EK_PL = {'Nicolas Anelka': 30, 'Jay-Jay Okocha|okocha': 30, 'Tuncay Şanlı|tuncay': 28, 'Mateja Kežman|kezman': 44, 'Kazım Kazım|kazim|colin kazim richards|kazim richards': 50,
         'Pierre van Hooijdonk|van hooijdonk': 54, 'Alpay Özalan|alpay': 50, 'Sergiy Rebrov|rebrov': 60, 'Joseph Yobo|yobo': 46, 'Miroslav Stoch|stoch': 66, 'Dalian Atkinson|atkinson': 74,
         'Jes Høgh|hogh': 78, 'Viorel Moldovan|moldovan': 80, 'Reto Ziegler|ziegler': 72, 'Diego Lugano|lugano': 56, 'André Santos|andre santos': 48, 'Dirk Kuyt|kuyt': 26, 'Raul Meireles|meireles': 40, 'Mason Greenwood|greenwood': 30,
         'Romelu Lukaku|lukaku': 18, 'Nathan Aké|ake': 40, 'Nani': 36, 'Ezgjan Alioski|alioski': 66, 'Emre Belözoğlu|emre': 30}
s = A[(A.competition_id == 'GB1') & A.player_id.isin(F.player_id)].groupby('player_id').size()
soru('fbd-pl', "Hem Fenerbahçe'de hem Premier Lig'de forma giymiş bir futbolcu", "1992–2026", {p: (1 + P.mv.get(p, 0)) ** -0.1 * (1 + v) ** 0.3 * ilgi.get(p, 1) ** 0.4 for p, v in s.items()})
q = SORULAR[-1][3]
for k, v in EK_PL.items():
    ekle(q, k, v)

# La Liga: yine 2012 öncesi elle
EK_LL = {'Roberto Carlos': 14, 'Emre Belözoğlu|emre': 28, 'Mehmet Topal|topal': 30, 'Rüştü Reçber|rustu': 26, 'Mehmet Aurélio|aurelio': 44, 'Daniel Güiza|guiza': 34, 'Nicolas Anelka|anelka': 38,
         'Mateja Kežman|kezman': 48, 'Ariel Ortega|ortega': 58, 'Diego Lugano|lugano': 60, 'Tayfun Korkut|tayfun': 54, 'Elvir Baljić|baljic': 56, 'Elvir Bolić|bolic': 72, 'Emil Kostadinov|kostadinov': 84,
         'Dalian Atkinson|atkinson': 86, 'Sabin Ilie|ilie': 88, 'Radomir Antić|antic': 82, 'Josico': 84, 'Vladimir Beschastnykh|beschastnykh|bescastnih': 86, 'Pierre Webó|webo': 62, 'Diego Ribas|diego': 48,
         'Idriss Kameni|kameni': 58, 'José Sosa|sosa': 60, 'Diego Perotti|perotti': 58, 'Adil Rami|rami': 60, 'Nani': 46, 'Garry Rodrigues': 78, 'Arda Güler|arda': 14}
s = A[(A.competition_id == 'ES1') & A.player_id.isin(F.player_id)].groupby('player_id').size()
soru('fbd-ll', "Hem Fenerbahçe'de hem La Liga'da forma giymiş bir futbolcu", "Tüm zamanlar · 2026'ya kadar", {p: (1 + P.mv.get(p, 0)) ** -0.1 * (1 + v) ** 0.3 * ilgi.get(p, 1) ** 0.4 for p, v in s.items()})
q = SORULAR[-1][3]; print('La Liga (veri):', q, file=sys.stderr)
for k, v in EK_LL.items():
    ekle(q, k, v)

# Satışlar
s = T[(T.from_club_id == FB) & (T.transfer_fee >= 5e6)].groupby('player_id').transfer_fee.max() / 1e6
soru('fbd-satis', "Fenerbahçe'nin en az 5 milyon € bonservisle sattığı bir futbolcu", "2012'den 2025–26 sonuna kadar", {p: (1 + P.mv.get(p, 0)) ** -0.4 * v ** 0.8 for p, v in s.items()})
SORULAR[-1][3].update({'Moussa Sow': 34, 'Giuliano': 58})   # emeklilerin transferleri veri setinde eksik

# Avrupa'da yenilen rakipler: ünlü kulüpler kolay, elemelerde geçilenler zor
KUL = {'Manchester United': ('Manchester United|man utd|manchester', 12), 'SL Benfica': ('Benfica', 22), 'Società Sportiva Lazio S.p.A.': ('Lazio', 20), 'Ajax Amsterdam': ('Ajax', 26),
       'Sevilla FC': ('Sevilla', 28), 'Olympique Marseille': ('Marsilya|marseille', 34), 'AS Monaco': ('Monaco', 36), 'Feyenoord Rotterdam': ('Feyenoord', 30),
       'Borussia Mönchengladbach': ('Borussia Mönchengladbach|gladbach|mgladbach|monchengladbach', 40), 'Nottingham Forest': ('Nottingham Forest|nottingham|forest', 34), 'VfB Stuttgart': ('Stuttgart', 38),
       'RSC Anderlecht': ('Anderlecht', 38), 'Rangers FC': ('Rangers|glasgow rangers', 36), 'Union Saint-Gilloise': ('Union Saint-Gilloise|union sg|usg|saint gilloise', 48),
       'Dynamo Kyiv': ('Dinamo Kiev|dynamo kyiv|kiev', 42), 'AO FK Zenit Sankt-Peterburg': ('Zenit|zenit st petersburg', 40), 'OGC Nice': ('Nice', 46), 'SC Braga': ('Braga|sporting braga', 50),
       'SK Slavia Prague': ('Slavia Prag|slavia praha|slavia', 52), 'Fußballclub Red Bull Salzburg': ('Red Bull Salzburg|salzburg', 50), 'FC Twente Enschede': ('Twente', 54),
       'Футбольный клуб "Локомотив" Москва': ('Lokomotiv Moskova|lokomotiv|lokomotiv moscow', 54), 'Royal Antwerp FC': ('Royal Antwerp|antwerp', 58), 'BATE Borisov': ('BATE Borisov|bate', 60),
       'FC Viktoria Plzen': ('Viktoria Plzeň|plzen|viktoria plzen', 58), 'Grasshopper Club Zurich': ('Grasshopper|grasshoppers', 62), 'NK Maribor': ('Maribor', 66), 'FC Lugano': ('Lugano', 62),
       'Austria Vienna': ('Austria Wien|austria viyana|austria vienna', 64), 'Ludogorets Razgrad': ('Ludogorets', 62), 'Molde Fotballklubb': ('Molde', 64), 'Spartak Trnava': ('Spartak Trnava|trnava', 66),
       'HJK Helsinki': ('HJK Helsinki|hjk|helsinki', 70), 'AEK Larnaca': ('AEK Larnaca|larnaca|larnaka', 70), 'AEL Limassol': ('AEL Limassol|ael|limassol', 72), 'Zorya Lugansk': ('Zorya Luhansk|zorya|zorya lugansk', 74),
       'FC Nordsjaelland': ('Nordsjælland|nordsjaelland', 72), 'Sportklub Puntigamer Sturm Graz': ('Sturm Graz', 76), 'APS Atromitos Athinon': ('Atromitos', 78), 'Sportsklubben Brann': ('Brann', 74),
       'FC Vaslui': ('Vaslui', 82), 'FC Zimbru Chisinau': ('Zimbru Kişinev|zimbru|zimbru chisinau', 86), '1.FC Slovacko': ('Slovácko|slovacko', 84)}
g = G.merge(G2, on='game_id'); g = g[(g.competition_id != 'TR1') & ((g.home_club_id == FB) | (g.away_club_id == FB))]
ev = g.home_club_id == FB
yen = set(g[ev & (g.home_club_goals > g.away_club_goals)].away_club_name) | set(g[~ev & (g.away_club_goals > g.home_club_goals)].home_club_name)
print('listede olmayan rakip:', yen - set(KUL), 'fazla:', set(KUL) - yen, file=sys.stderr)
SORULAR.append(('fbd-yendi', "Fenerbahçe'nin Avrupa kupalarında yendiği bir kulüp", "2012'den 2025–26 sonuna kadar · ön elemeler dahil", dict(KUL[k] for k in yen)))

with open(OUT, 'w', encoding='utf-8') as f:
    f.write("# Doksan · Fenerbahçe soruları, veri setinden (tools/tm/tm_fb.py)\n\n")
    for id_, q, n, r in SORULAR:
        f.write(f'## {id_} | {q} | {n}\n' + ''.join(f'{TAKMA.get(k, k)} = {v}\n' for k, v in sorted(r.items(), key=lambda x: x[1])) + '\n')
print(len(SORULAR), 'soru')

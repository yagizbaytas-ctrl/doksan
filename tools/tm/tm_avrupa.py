#!/usr/bin/env python3
"""Transfermarkt veri setinden Avrupa'nın büyük liglerine odaklı Doksan soruları.

Kullanım:  python3 tm_avrupa.py <veri_klasörü> <çıktı.txt>
Maç kayıtları 2012-13'ten başlar; soru notunda dönem yazar.
Bilinirlik: en yüksek piyasa değeri × sorudaki kulüp/ligde oynadığı maç × soruya katkı (gol vb.).
"""
import math, sys
from itertools import combinations
from pathlib import Path
import pandas as pd

D = Path(sys.argv[1]); OUT = Path(sys.argv[2])
DONEM = '2012–2026'

# id: (ad, bulunma hali)
KULUP = {
    985: ('Manchester United', "Manchester United'da"), 281: ('Manchester City', "Manchester City'de"),
    31: ('Liverpool', "Liverpool'da"), 631: ('Chelsea', "Chelsea'de"), 11: ('Arsenal', "Arsenal'de"),
    148: ('Tottenham', "Tottenham'da"),
    418: ('Real Madrid', "Real Madrid'de"), 131: ('Barcelona', "Barcelona'da"), 13: ('Atlético Madrid', "Atlético Madrid'de"),
    368: ('Sevilla', "Sevilla'da"), 1049: ('Valencia', "Valencia'da"),
    506: ('Juventus', "Juventus'ta"), 5: ('Milan', "Milan'da"), 46: ('Inter', "Inter'de"), 6195: ('Napoli', "Napoli'de"),
    12: ('Roma', "Roma'da"), 398: ('Lazio', "Lazio'da"),
    27: ('Bayern Münih', "Bayern Münih'te"), 16: ('Borussia Dortmund', "Borussia Dortmund'da"), 15: ('Bayer Leverkusen', "Bayer Leverkusen'de"),
    583: ('PSG', "PSG'de"),
}
TURK = {141: 'Galatasaray', 36: 'Fenerbahçe', 114: 'Beşiktaş'}
# Bankada zaten olan çiftler: realbarca, milaninter
VAR_OLAN = {frozenset((418, 131)), frozenset((5, 46))}
LIG = {'GB1': "Premier Lig'de", 'ES1': "La Liga'da", 'IT1': "Serie A'da", 'L1': "Bundesliga'da"}
LIG_AD = {'GB1': 'Premier Lig', 'ES1': 'La Liga', 'IT1': 'Serie A', 'L1': 'Bundesliga'}

P = pd.read_csv(D / 'players.csv.gz')
G = pd.read_csv(D / 'games.csv.gz', usecols=['game_id', 'competition_id', 'season', 'round', 'home_club_id', 'away_club_id'])
A = pd.read_csv(D / 'appearances.csv.gz', usecols=['game_id', 'player_id', 'player_club_id', 'competition_id', 'goals', 'minutes_played'])
A = A.merge(G[['game_id', 'season']], on='game_id')

mv = P.set_index('player_id').highest_market_value_in_eur.fillna(0) / 1e6
isim = P.set_index('player_id').name.str.replace(r'[\u200b-\u200f\u202a-\u202e\ufeff]', '', regex=True).str.strip()
uyruk = P.set_index('player_id').country_of_citizenship
oyna = A[A.minutes_played > 0]
kulup_mac = oyna.groupby(['player_club_id', 'player_id']).size()
lig_mac = oyna.groupby(['competition_id', 'player_id']).size()

ALFA = 1.7
def puanla(w):
    w = {k: v ** ALFA for k, v in w.items()}
    S = sum(w.values())
    return {k: min(100, max(10, round(33.3 * math.log10(S / max(v, 1e-9))))) for k, v in w.items()}

SORULAR = []
def soru(id_, q, pids, mac, katki=None, mn=3, mx=120, n=DONEM):
    """mac: player_id -> bağlamdaki maç sayısı; katki: player_id -> gol vb."""
    by = {}
    for p in dict.fromkeys(pids):
        if p in isim.index and isinstance(isim[p], str):
            by.setdefault(isim[p], []).append(p)
    if not (mn <= len(by) <= mx):
        return False
    w = {nm: sum((1 + mv.get(p, 0)) ** 0.6 * (1 + mac.get(p, 0)) ** 0.5 * (1 + (katki or {}).get(p, 0)) ** 0.6 for p in ps)
         for nm, ps in by.items()}
    SORULAR.append((id_, q, n, puanla(w)))
    return True

def kadro(c):
    return set(kulup_mac.loc[c].index) if c in kulup_mac.index.get_level_values(0) else set()
def mac_of(*clubs):
    m = {}
    for c in clubs:
        if c in kulup_mac.index.get_level_values(0):
            for p, v in kulup_mac.loc[c].items():
                m[p] = m.get(p, 0) + v
    return m

# 1) İki kulüpte de oynamış (Avrupa × Avrupa)
for a, b in combinations(KULUP, 2):
    if frozenset((a, b)) in VAR_OLAN:
        continue
    soru(f'eu-kk-{a}-{b}', f'Hem {KULUP[a][0]} hem {KULUP[b][0]} formasıyla resmi maça çıkmış bir futbolcu',
         kadro(a) & kadro(b), mac_of(a, b), mn=4)
# 1b) Türk büyükleri × Avrupa (az sayıda, en az 3 cevap)
for t in TURK:
    for c in KULUP:
        soru(f'eu-tk-{t}-{c}', f'Hem {TURK[t]} hem {KULUP[c][0]} formasıyla resmi maça çıkmış bir futbolcu',
             kadro(t) & kadro(c), mac_of(t, c))

# 2) Derbiler
DERBI = [(418, 131, 'El Clásico (Real Madrid–Barcelona)'), (418, 13, 'Madrid derbisi'), (985, 281, 'Manchester derbisi'),
         (11, 148, 'Kuzey Londra derbisi (Arsenal–Tottenham)'), (31, 985, 'Liverpool–Manchester United maçı'),
         (5, 46, 'Milano derbisi'), (506, 46, "Derby d'Italia (Juventus–Inter)"), (12, 398, 'Roma derbisi'),
         (27, 16, 'Der Klassiker (Bayern–Dortmund)'), (31, 631, 'Liverpool–Chelsea maçı'), (11, 631, 'Arsenal–Chelsea maçı')]
for a, b, ad in DERBI:
    ids = G[((G.home_club_id == a) & (G.away_club_id == b)) | ((G.home_club_id == b) & (G.away_club_id == a))].game_id
    gl = A[A.game_id.isin(ids) & (A.goals > 0)].groupby('player_id').goals.sum()
    soru(f'eu-der-{a}-{b}', f'{ad} gol atmış bir futbolcu'.replace(') gol', ') golü').replace('derbisi gol', "derbisinde gol").replace('maçı gol', 'maçında gol').replace('(Real Madrid–Barcelona) golü', "(Real Madrid–Barcelona) maçında gol").replace('(Arsenal–Tottenham) golü', '(Arsenal–Tottenham) maçında gol').replace('(Juventus–Inter) golü', '(Juventus–Inter) maçında gol').replace('(Bayern–Dortmund) golü', '(Bayern–Dortmund) maçında gol'),
         gl.index, mac_of(a, b), gl.to_dict())

# 3) Lig istatistikleri
for lig, yer in LIG.items():
    sz = A[A.competition_id == lig].groupby(['season', 'player_id']).goals.sum().reset_index()
    lm = lig_mac.loc[lig].to_dict()
    kral = sz[sz.goals == sz.groupby('season').goals.transform('max')]   # ortak gol kralları dahil
    soru(f'eu-kral-{lig}', f'{LIG_AD[lig]} gol krallığı yaşamış bir futbolcu', kral.player_id, lm, mn=3)
    y20 = sz[sz.goals >= 20]
    soru(f'eu-20-{lig}', f'{yer} tek sezonda en az 20 gol atmış bir futbolcu', y20.player_id, lm, y20.groupby('player_id').goals.max().to_dict())
    h4 = A[(A.competition_id == lig) & (A.goals >= 4)]
    soru(f'eu-4g-{lig}', f'{yer} tek maçta en az 4 gol atmış bir futbolcu', h4.player_id, lm)

# 4) Şampiyonlar Ligi
cl = A[A.competition_id == 'CL']; clm = lig_mac.loc['CL'].to_dict()
ht = cl[cl.goals >= 3]
soru('eu-cl-ht', "Şampiyonlar Ligi'nde hat-trick yapmış bir futbolcu", ht.player_id, clm, ht.groupby('player_id').size().to_dict())
fin = G[(G.competition_id == 'CL') & (G['round'].astype(str).str.lower().str.contains('final')) & ~(G['round'].astype(str).str.lower().str.contains('semi|quarter|1/'))].game_id
fg = A[A.game_id.isin(fin) & (A.goals > 0)].groupby('player_id').goals.sum()
soru('eu-cl-final', "Şampiyonlar Ligi finalinde gol atmış bir futbolcu", fg.index, clm, fg.to_dict())
elf = G[(G.competition_id == 'EL') & (G['round'].astype(str).str.lower().str.contains('final')) & ~(G['round'].astype(str).str.lower().str.contains('semi|quarter|1/'))].game_id
eg = A[A.game_id.isin(elf) & (A.goals > 0)].groupby('player_id').goals.sum()
soru('eu-el-final', "Avrupa Ligi finalinde gol atmış bir futbolcu", eg.index, lig_mac.loc['EL'].to_dict(), eg.to_dict())

# 5) Büyük kulüp × uyruk: kulüp başına en kalabalık yabancı uyruklar (5–40 cevap)
ULKE = {'Brazil': 'Brezilyalı', 'Argentina': 'Arjantinli', 'France': 'Fransız', 'Portugal': 'Portekizli', 'Netherlands': 'Hollandalı',
        'Spain': 'İspanyol', 'Germany': 'Alman', 'Italy': 'İtalyan', 'England': 'İngiliz', 'Belgium': 'Belçikalı',
        'Uruguay': 'Uruguaylı', 'Croatia': 'Hırvat', 'Serbia': 'Sırp', 'Colombia': 'Kolombiyalı', 'Senegal': 'Senegalli',
        "Cote d'Ivoire": 'Fildişili', 'Nigeria': 'Nijeryalı', 'Morocco': 'Faslı', 'Denmark': 'Danimarkalı', 'Poland': 'Polonyalı',
        'Austria': 'Avusturyalı', 'Switzerland': 'İsviçreli', 'Norway': 'Norveçli', 'Sweden': 'İsveçli', 'Japan': 'Japon',
        'Korea, South': 'Güney Koreli', 'United States': 'Amerikalı', 'Mexico': 'Meksikalı', 'Chile': 'Şilili', 'Ghana': 'Ganalı',
        'Cameroon': 'Kamerunlu', 'Egypt': 'Mısırlı', 'Algeria': 'Cezayirli', 'Scotland': 'İskoç', 'Wales': 'Galli', 'Greece': 'Yunan',
        'Slovakia': 'Slovak', 'Ukraine': 'Ukraynalı', 'Türkiye': 'Türk'}
EV = {985: 'England', 281: 'England', 31: 'England', 631: 'England', 11: 'England', 148: 'England', 418: 'Spain', 131: 'Spain',
      13: 'Spain', 368: 'Spain', 1049: 'Spain', 506: 'Italy', 5: 'Italy', 46: 'Italy', 6195: 'Italy', 12: 'Italy', 398: 'Italy',
      27: 'Germany', 16: 'Germany', 15: 'Germany', 583: 'France'}
for c in KULUP:
    k = list(kadro(c)); m = mac_of(c)
    say = pd.Series([uyruk.get(p) for p in k]).value_counts()
    secilen = [u for u in say.index if u in ULKE and u != EV[c] and 5 <= say[u] <= 40][:2]
    if 'Türkiye' in say.index and say['Türkiye'] >= 3 and 'Türkiye' not in secilen:
        secilen.append('Türkiye')
    for u in secilen:
        soru(f'eu-ku-{c}-{u[:3].lower()}', f'{KULUP[c][1]} forma giymiş bir {ULKE[u]} futbolcu',
             [p for p in k if uyruk.get(p) == u], m, mn=3 if u == 'Türkiye' else 5)

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# Doksan · Avrupa büyük ligleri (Transfermarkt veri seti, dcaribou/transfermarkt-datasets)\n\n')
    for id_, q, n, r in SORULAR:
        f.write(f'## {id_} | {q} | {n}\n')
        for nm, sc in sorted(r.items(), key=lambda x: x[1]):
            f.write(f'{nm} = {sc}\n')
        f.write('\n')
print(f'{len(SORULAR)} soru → {OUT}')

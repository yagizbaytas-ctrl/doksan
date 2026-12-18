#!/usr/bin/env python3
"""Transfermarkt veri setinden yeni soru tipleri (2012–2026 maç kayıtları):
  kd-   şampiyon kadroları (lig şampiyonları ve Şampiyonlar Ligi kazananları)
  ta-   bir yıldızın takım arkadaşları (aynı maçta aynı formayla sahaya çıkanlar)
  htk-  bir büyük kulübe karşı hat-trick yapanlar

Kullanım:  python3 tm_tipler.py <veri_klasörü> <çıktı.txt>
"""
import ast, math, re, sys
from pathlib import Path
import pandas as pd

D = Path(sys.argv[1]); OUT = Path(sys.argv[2])

# id: (ad, bulunma hali, yönelme hali)
KULUP = {
    985: ('Manchester United', "Manchester United'da", "Manchester United'a"),
    281: ('Manchester City', "Manchester City'de", "Manchester City'ye"),
    31: ('Liverpool', "Liverpool'da", "Liverpool'a"), 631: ('Chelsea', "Chelsea'de", "Chelsea'ye"),
    11: ('Arsenal', "Arsenal'de", "Arsenal'e"), 148: ('Tottenham', "Tottenham'da", "Tottenham'a"),
    1003: ('Leicester City', "Leicester City'de", "Leicester City'ye"),
    418: ('Real Madrid', "Real Madrid'de", "Real Madrid'e"), 131: ('Barcelona', "Barcelona'da", "Barcelona'ya"),
    13: ('Atlético Madrid', "Atlético Madrid'de", "Atlético Madrid'e"), 368: ('Sevilla', "Sevilla'da", "Sevilla'ya"),
    1049: ('Valencia', "Valencia'da", "Valencia'ya"),
    506: ('Juventus', "Juventus'ta", "Juventus'a"), 5: ('Milan', "Milan'da", "Milan'a"), 46: ('Inter', "Inter'de", "Inter'e"),
    6195: ('Napoli', "Napoli'de", "Napoli'ye"), 12: ('Roma', "Roma'da", "Roma'ya"), 398: ('Lazio', "Lazio'da", "Lazio'ya"),
    27: ('Bayern Münih', "Bayern Münih'te", "Bayern Münih'e"), 16: ('Borussia Dortmund', "Borussia Dortmund'da", "Borussia Dortmund'a"),
    15: ('Bayer Leverkusen', "Bayer Leverkusen'de", "Bayer Leverkusen'e"),
    583: ('PSG', "PSG'de", "PSG'ye"), 162: ('Monaco', "Monaco'da", "Monaco'ya"), 1082: ('Lille', "Lille'de", "Lille'e"),
    141: ('Galatasaray', "Galatasaray'da", "Galatasaray'a"), 36: ('Fenerbahçe', "Fenerbahçe'de", "Fenerbahçe'ye"),
    114: ('Beşiktaş', "Beşiktaş'ta", "Beşiktaş'a"), 449: ('Trabzonspor', "Trabzonspor'da", "Trabzonspor'a"),
    6890: ('Başakşehir', "Başakşehir'de", "Başakşehir'e"),
}
LIG_AD = {'GB1': 'Premier Lig', 'ES1': 'La Liga', 'IT1': 'Serie A', 'L1': 'Bundesliga', 'FR1': 'Ligue 1', 'TR1': 'Süper Lig'}
LIG_I = {'GB1': "Premier Lig'i", 'ES1': "La Liga'yı", 'IT1': "Serie A'yı", 'L1': "Bundesliga'yı", 'FR1': "Ligue 1'i", 'TR1': "Süper Lig'i"}
# Çok kez şampiyon olan kulüplerde yalnızca bu sezonlar (sezon = başladığı yıl)
SECILI = {('ES1', 131): {2012, 2014, 2024}, ('ES1', 418): {2016, 2019, 2023}, ('GB1', 281): {2013, 2017, 2022},
          ('L1', 27): {2012, 2019, 2025}, ('IT1', 506): {2013, 2016, 2019}, ('FR1', 583): {2012, 2017, 2024},
          ('TR1', 141): {2012, 2017, 2023}, ('IT1', 46): {2020, 2023}, ('TR1', 114): {2015, 2020}}
def sezon(s): return f'{s}–{str(s + 1)[2:]}'

P = pd.read_csv(D / 'players.csv.gz')
G = pd.read_csv(D / 'games.csv.gz', usecols=['game_id', 'competition_id', 'season', 'round', 'home_club_id', 'away_club_id'])
CG = pd.read_csv(D / 'club_games.csv.gz', usecols=['game_id', 'club_id', 'own_goals', 'opponent_goals', 'is_win'])
A = pd.read_csv(D / 'appearances.csv.gz', usecols=['game_id', 'player_id', 'player_club_id', 'goals', 'minutes_played'])
A = A[A.minutes_played > 0].merge(G, on='game_id')

mv = P.set_index('player_id').highest_market_value_in_eur.fillna(0) / 1e6
# Türkçe karakter düzeltmeleri tm_sorular.py'deki TR_DUZELT sözlüğünden (dosya çalıştırılmadan okunur)
_src = (Path(__file__).parent / 'tm_sorular.py').read_text(encoding='utf-8')
TR_DUZELT = ast.literal_eval(re.search(r'TR_DUZELT = (\{.*?\})\n', _src, re.S).group(1))
TR_DUZELT.update({'Dzeko': 'Džeko', 'Inler': 'İnler'})
def ad(name):
    s = str(name)
    for k, v in TR_DUZELT.items():
        s = ' '.join(v if w == k else w for w in s.split(' ')) if ' ' not in k else s.replace(k, v)
    return s
isim = P.set_index('player_id').name.str.replace(r'[\u200b-\u200f\u202a-\u202e\ufeff]', '', regex=True).str.strip().map(ad)

ALFA = 1.7
def puanla(w):
    w = {k: v ** ALFA for k, v in w.items()}
    S = sum(w.values())
    return {k: min(100, max(10, round(33.3 * math.log10(S / max(v, 1e-9))))) for k, v in w.items()}

SORULAR = []
def soru(id_, q, n, agirlik, mn=3):
    """agirlik: player_id -> bağlamdaki maç/katkı ağırlığı (piyasa değeriyle çarpılır)"""
    by = {}
    for p, a in agirlik.items():
        if p in isim.index and isinstance(isim[p], str):
            by[isim[p]] = by.get(isim[p], 0) + (1 + mv.get(p, 0)) ** 0.6 * a
    if len(by) < mn:
        return
    SORULAR.append((id_, q, n, puanla(by)))

# 1) Lig şampiyonu kadroları: o sezon ligde en az 5 maça çıkanlar
lg = CG.merge(G[['game_id', 'competition_id', 'season']], on='game_id')
lg = lg[lg.competition_id.isin(LIG_AD)]
lg = lg.assign(p=lg.is_win * 3 + (lg.own_goals == lg.opponent_goals), av=lg.own_goals - lg.opponent_goals)
tab = lg.groupby(['competition_id', 'season', 'club_id']).agg(p=('p', 'sum'), av=('av', 'sum')).reset_index()
sampiyon = tab.sort_values(['p', 'av'], ascending=False).groupby(['competition_id', 'season']).head(1)
for _, r in sampiyon.sort_values(['competition_id', 'season']).iterrows():
    lig, s, c = r.competition_id, int(r.season), int(r.club_id)
    if c not in KULUP or (lig, c) in SECILI and s not in SECILI[(lig, c)]:
        continue
    if lig == 'FR1' and c == 583 and s not in SECILI[(lig, c)]:
        continue
    x = A[(A.competition_id == lig) & (A.season == s) & (A.player_club_id == c)].groupby('player_id').goals.agg(['size', 'sum'])
    x = x[x['size'] >= 5]
    m = x['size'] * (1 + x['sum']) ** 0.4   # maç sayısı × o sezonki gol katkısı
    soru(f'kd-{lig}-{s}', f"{sezon(s)} sezonunda {LIG_I[lig]} kazanan {KULUP[c][0]} kadrosundan bir futbolcu",
         'ligde en az 5 maç', (m ** 1.0).to_dict())

# 2) Şampiyonlar Ligi kazananları: o sezon ŞL'de en az 3 maça çıkanlar
fin = G[(G.competition_id == 'CL') & (G['round'].astype(str).str.lower() == 'final')]
for _, f in fin.sort_values('season').iterrows():
    w = CG[(CG.game_id == f.game_id) & (CG.is_win == 1)]
    if w.empty:   # penaltılarla biten finalde is_win boş kalabilir: elle bakılır
        print('kazanan belirsiz:', f.season, file=sys.stderr); continue
    c, s = int(w.club_id.iloc[0]), int(f.season)
    m = A[(A.competition_id == 'CL') & (A.season == s) & (A.player_club_id == c)].groupby('player_id').size()
    m = m[m >= 3]
    soru(f'kd-CL-{s}', f"{sezon(s)} sezonunda Şampiyonlar Ligi'ni kazanan {KULUP.get(c, (str(c),))[0]} kadrosundan bir futbolcu",
         'ŞL\'de en az 3 maç', m.to_dict())

# 3) Takım arkadaşları: yıldızla aynı maçta aynı kulüpte sahaya çıkmış (en az 10 maç, en çok 80 cevap)
# (veri setindeki ad, kulüp, soruda görünen ad + ilgi eki)
YILDIZ = [('Lionel Messi', 131, "Lionel Messi'nin"), ('Cristiano Ronaldo', 418, "Cristiano Ronaldo'nun"),
          ('Cristiano Ronaldo', 506, "Cristiano Ronaldo'nun"), ('Mohamed Salah', 31, "Mohamed Salah'ın"),
          ('Kevin De Bruyne', 281, "Kevin De Bruyne'nin"), ('Erling Haaland', 281, "Erling Haaland'ın"),
          ('Robert Lewandowski', 27, "Robert Lewandowski'nin"), ('Kylian Mbappé', 583, "Kylian Mbappé'nin"),
          ('Neymar', 583, "Neymar'ın"), ('Harry Kane', 148, "Harry Kane'in"), ('Zlatan Ibrahimović', 583, "Zlatan İbrahimović'in"),
          ('Antoine Griezmann', 13, "Antoine Griezmann'ın"), ('Gianluigi Buffon', 506, "Gianluigi Buffon'un"),
          ('Francesco Totti', 12, "Francesco Totti'nin"), ('Sergio Ramos', 418, "Sergio Ramos'un"),
          ('Thomas Müller', 27, "Thomas Müller'in"), ('Marco Reus', 16, "Marco Reus'un"), ('Wayne Rooney', 985, "Wayne Rooney'nin"),
          ('Eden Hazard', 631, "Eden Hazard'ın"), ('Sergio Agüero', 281, "Sergio Agüero'nun"),
          ('Fernando Muslera', 141, "Fernando Muslera'nın"), ('Mauro Icardi', 141, "Mauro Icardi'nin"),
          ('Edin Dzeko', 36, "Edin Džeko'nun"), ('Ricardo Quaresma', 114, "Ricardo Quaresma'nın"),
          ('Wesley Sneijder', 141, "Wesley Sneijder'in"), ('Burak Yilmaz', 141, "Burak Yılmaz'ın")]
for veri_ad, c, ilgi in YILDIZ:
    ids = P[P.name.str.contains(veri_ad.split()[-1][:6], na=False) & P.name.str.startswith(veri_ad.split()[0])].player_id.tolist()
    if not ids:
        print('bulunamadı:', veri_ad, file=sys.stderr); continue
    pid = max(ids, key=lambda p: mv.get(p, 0))
    oyun = A[(A.player_id == pid) & (A.player_club_id == c)].game_id
    t = A[A.game_id.isin(oyun) & (A.player_club_id == c) & (A.player_id != pid)].groupby('player_id').size()
    t = t[t >= 10].sort_values(ascending=False).head(80)
    soru(f'ta-{pid}-{c}', f"{ilgi} {KULUP[c][1]} birlikte sahaya çıktığı bir takım arkadaşı",
         'en az 10 maç birlikte · 2012–2026', (t ** 0.8).to_dict(), mn=10)

# 4) Büyük kulübe karşı hat-trick
A['rakip'] = A.away_club_id.where(A.player_club_id == A.home_club_id, A.home_club_id)
ht = A[A.goals >= 3]
for c in [985, 281, 31, 631, 11, 148, 418, 131, 13, 368, 1049, 506, 5, 46, 6195, 12, 398, 27, 16, 15, 583, 141, 36, 114, 449]:
    h = ht[ht.rakip == c].groupby('player_id').size()
    soru(f'htk-{c}', f"{KULUP[c][2]} karşı hat-trick yapmış bir futbolcu", '2012–2026, tüm resmi maçlar', (h * 3).to_dict())

# Sık kullanılan kısa adlar
TAKMA = {'Vinicius Junior': 'Vinícius Júnior|vinicius|vini|vini jr', 'Neymar': 'Neymar|neymar jr',
         'Cristiano Ronaldo': 'Cristiano Ronaldo|cr7|ronaldo', 'Kevin De Bruyne': 'Kevin De Bruyne|kdb'}
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# Doksan · şampiyon kadroları, takım arkadaşları, hat-trickler (Transfermarkt veri seti, dcaribou/transfermarkt-datasets)\n\n')
    for id_, q, n, r in SORULAR:
        f.write(f'## {id_} | {q} | {n}\n')
        for nm, sc in sorted(r.items(), key=lambda x: x[1]):
            f.write(f'{TAKMA.get(nm, nm)} = {sc}\n')
        f.write('\n')
print(f'{len(SORULAR)} soru → {OUT}')

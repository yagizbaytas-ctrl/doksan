#!/usr/bin/env python3
"""Transfermarkt veri setinden (dcaribou/transfermarkt-datasets) Doksan soruları üretir.

Kullanım:  python3 tm_sorular.py <veri_klasörü> <çıktı.txt>
Veri:      players, clubs, appearances, games, transfers .csv.gz dosyaları
Çıktı:     sorular/*.txt biçimi (elle.mjs ile JSON'a, birlestir.mjs ile bankaya)

Bilinirlik (w): en yüksek piyasa değeri × Süper Lig'de oynadığı maç × soruya özgü katkı.
Puan: r = 33.3·log10(Σw / w), 10–100.  Maç kayıtları 2012-13 sezonundan başlar.
"""
import math, sys
from pathlib import Path
import pandas as pd

D = Path(sys.argv[1]); OUT = Path(sys.argv[2])
GS, FB, BJK, TS = 141, 36, 114, 449
BUYUK = {GS: ('Galatasaray', "Galatasaray'da", "Galatasaray'ı", 'Galatasaray forması ile'),
         FB: ('Fenerbahçe', "Fenerbahçe'de", "Fenerbahçe'yi", 'Fenerbahçe forması ile'),
         BJK: ('Beşiktaş', "Beşiktaş'ta", "Beşiktaş'ı", 'Beşiktaş forması ile'),
         TS: ('Trabzonspor', "Trabzonspor'da", "Trabzonspor'u", 'Trabzonspor forması ile')}
DONEM = '2012–2026'

P = pd.read_csv(D / 'players.csv.gz')
G = pd.read_csv(D / 'games.csv.gz', usecols=['game_id', 'competition_id', 'season', 'home_club_id', 'away_club_id',
                                              'home_club_manager_name', 'away_club_manager_name'])
A = pd.read_csv(D / 'appearances.csv.gz', usecols=['game_id', 'player_id', 'player_club_id', 'competition_id', 'goals', 'minutes_played'])
A = A.merge(G[['game_id', 'season']], on='game_id')
T = pd.read_csv(D / 'transfers.csv.gz')

# --- İsimler: veri setinde Türkçe harfler bazen eksik ("Burak Yilmaz"). Yaygın parçaları düzelt.
TR_DUZELT = {'Yilmaz': 'Yılmaz', 'Selcuk': 'Selçuk', 'Inan': 'İnan', 'Belözoglu': 'Belözoğlu', 'Ozan': 'Ozan',
             'Caglar': 'Çağlar', 'Soyuncu': 'Söyüncü', 'Cengiz Under': 'Cengiz Ünder', 'Emre Cakar': 'Emre Çakar',
             'Gokhan': 'Gökhan', 'Tore': 'Töre', 'Ozyakup': 'Özyakup', 'Oguzhan': 'Oğuzhan', 'Sahin': 'Şahin',
             'Gonul': 'Gönül', 'Gulbahar': 'Gülbahar', 'Kokcu': 'Kökçü', 'Orkun': 'Orkun', 'Unal': 'Ünal',
             'Akturkoglu': 'Aktürkoğlu', 'Ilkay': 'İlkay', 'Gundogan': 'Gündoğan', 'Calhanoglu': 'Çalhanoğlu',
             'Kadioglu': 'Kadıoğlu', 'Bayindir': 'Bayındır', 'Kaldirim': 'Kaldırım', 'Sener': 'Şener', 'Ozbayrakli': 'Özbayraklı',
             'Isik': 'Işık', 'Ucan': 'Uçan',
             'Sahan': 'Şahan', 'Volkan Sen': 'Volkan Şen', 'Cigerci': 'Ciğerci', 'Sarioglu': 'Sarıoğlu', 'Aydin': 'Aydın',
             'Kisa': 'Kısa', 'Bozdogan': 'Bozdoğan', 'Mustafa Resit Akcay': 'Mustafa Reşit Akçay', 'Seref Cicek': 'Şeref Çiçek',
             'Gumus': 'Gümüş', 'Koybasi': 'Köybaşı', 'Gunok': 'Günok', 'Ozturk': 'Öztürk', 'Oztekin': 'Öztekin',
             'Cakir': 'Çakır', 'Elmali': 'Elmalı', 'Caglayan': 'Çağlayan', 'Omur': 'Ömür', 'Tokoz': 'Toköz', 'Gonen': 'Gönen',
             'Guvenc': 'Güvenç', 'Erdogan': 'Erdoğan', 'Akgun': 'Akgün', 'Ciftpinar': 'Çiftpınar', 'Karapinar': 'Karapınar',
             'Gole': 'Göle', 'Calimbay': 'Çalımbay', 'Derelioglu': 'Derelioğlu', 'Tekelioglu': 'Tekelioğlu', 'Akcicek': 'Akçiçek',
             'Ozcan': 'Özcan', 'Yuksel': 'Yüksel', 'Kucuk': 'Küçük', 'Gunes': 'Güneş', 'Senol': 'Şenol', 'Ismail': 'İsmail',
             'Umit': 'Ümit', 'Ozil': 'Özil', 'Hamzaoglu': 'Hamzaoğlu', 'Oguz': 'Oğuz', 'Dogan': 'Doğan', 'Yigit': 'Yiğit',
             'Ugur': 'Uğur', 'Ugurcan': 'Uğurcan', 'Mert Gunok': 'Mert Günok', 'Altintop': 'Altıntop', 'Mandirali': 'Mandıralı', 'Günes': 'Güneş', 'Saatci': 'Saatçı', 'Ozbayrakli': 'Özbayraklı'}
def ad(name):
    s = str(name)
    for k, v in TR_DUZELT.items():
        s = ' '.join(v if w == k else w for w in s.split(' ')) if ' ' not in k else s.replace(k, v)
    return s

mv = P.set_index('player_id').highest_market_value_in_eur.fillna(0) / 1e6
isim = P.set_index('player_id').name.map(ad)
uyruk = P.set_index('player_id').country_of_citizenship
tr_mac = A[A.competition_id == 'TR1'].groupby('player_id').size()

def bilinirlik(pid, katki=0):
    return (1 + mv.get(pid, 0)) ** 0.6 * (1 + tr_mac.get(pid, 0)) ** 0.5 * (1 + katki) ** 0.6

ALFA = 1.7   # >1: bilinen ile nadir arasındaki farkı açar (uzun listelerde bariz cevap da BURUN DİBİ olsun)
def puanla(w):
    w = {k: v ** ALFA for k, v in w.items()}
    S = sum(w.values())
    return {k: min(100, max(10, round(33.3 * math.log10(S / max(v, 1e-9))))) for k, v in w.items()}

SORULAR = []
# Bankada zaten olan temalar (gsbr, fbbr, bjkpt, fbnl) ve verisi zayıf soru
ATLA = {'tm-ku-141-bra', 'tm-ku-36-bra', 'tm-ku-114-por', 'tm-ku-36-net', 'tm-al7-449'}
def soru(id_, q, pids, katki=None, mn=3, mx=120, n=DONEM):
    if id_ in ATLA:
        return
    pids = [p for p in dict.fromkeys(pids) if p in isim.index and isinstance(isim[p], str)]
    # aynı isimli iki oyuncu: oyunda ayırt edilemez, birleştir
    by = {}
    for p in pids:
        by.setdefault(isim[p], []).append(p)
    if not (mn <= len(by) <= mx):
        return
    w = {nm: sum(bilinirlik(p, (katki or {}).get(p, 0)) for p in ps) for nm, ps in by.items()}
    SORULAR.append((id_, q, n, puanla(w)))

# 1) Derbilerde gol
def derbi(a, b):
    ids = G[((G.home_club_id == a) & (G.away_club_id == b)) | ((G.home_club_id == b) & (G.away_club_id == a))].game_id
    gl = A[A.game_id.isin(ids) & (A.goals > 0)].groupby('player_id').goals.sum()
    return gl
for a, b in [(GS, FB), (GS, BJK), (FB, BJK), (TS, GS), (TS, FB), (TS, BJK)]:
    gl = derbi(a, b)
    soru(f'tm-der-{a}-{b}', f'{BUYUK[a][0]}–{BUYUK[b][0]} maçında gol atmış bir futbolcu', gl.index, gl.to_dict())

# 2) Süper Lig sezon golleri
sz = A[A.competition_id == 'TR1'].groupby(['season', 'player_id']).goals.sum().reset_index()
yirmi = sz[sz.goals >= 20]
soru('tm-sl20', "Süper Lig'de tek sezonda en az 20 gol atmış bir futbolcu", yirmi.player_id, yirmi.groupby('player_id').goals.max().to_dict())
kral = sz.sort_values('goals', ascending=False).groupby('season').head(1)
soru('tm-slkral', "Süper Lig'de gol krallığı yaşamış bir futbolcu", kral.player_id, {}, mn=3)

# 3) Tek maçta 4+ gol (Süper Lig)
dort = A[(A.competition_id == 'TR1') & (A.goals >= 4)]
soru('tm-sl4', "Süper Lig'de tek maçta en az 4 gol atmış bir futbolcu", dort.player_id)

# 4) Büyük kulüple Şampiyonlar Ligi / Avrupa Ligi golü
for c in BUYUK:
    for comp, cad in [('CL', 'Şampiyonlar Ligi'), ('EL', 'Avrupa Ligi')]:
        gl = A[(A.player_club_id == c) & (A.competition_id == comp) & (A.goals > 0)].groupby('player_id').goals.sum()
        soru(f'tm-{comp.lower()}-{c}', f"{cad}'nde {BUYUK[c][3]} gol atmış bir futbolcu", gl.index, gl.to_dict())

# 5) Büyük kulüp × uyruk (resmi maç)
ULKE = {'Brazil': 'Brezilyalı', 'Netherlands': 'Hollandalı', 'Portugal': 'Portekizli', 'Nigeria': 'Nijeryalı',
        'Senegal': 'Senegalli', 'France': 'Fransız', 'Argentina': 'Arjantinli', 'Uruguay': 'Uruguaylı', 'Germany': 'Alman',
        'Spain': 'İspanyol', 'Italy': 'İtalyan', 'Belgium': 'Belçikalı', 'Croatia': 'Hırvat', 'Serbia': 'Sırp',
        'Colombia': 'Kolombiyalı', 'Cameroon': 'Kamerunlu', "Cote d'Ivoire": 'Fildişili', 'Morocco': 'Faslı',
        'Greece': 'Yunan', 'Bosnia-Herzegovina': 'Bosnalı', 'Norway': 'Norveçli', 'Sweden': 'İsveçli', 'Denmark': 'Danimarkalı',
        'Poland': 'Polonyalı', 'Czech Republic': 'Çek', 'Austria': 'Avusturyalı', 'Switzerland': 'İsviçreli',
        'Japan': 'Japon', 'Korea, South': 'Güney Koreli', 'England': 'İngiliz', 'Ghana': 'Ganalı', 'Egypt': 'Mısırlı',
        'Algeria': 'Cezayirli', 'Chile': 'Şilili', 'Mexico': 'Meksikalı', 'United States': 'Amerikalı', 'Romania': 'Romen',
        'Ukraine': 'Ukraynalı', 'Russia': 'Rus', 'Slovakia': 'Slovak', 'Slovenia': 'Sloven', 'North Macedonia': 'Kuzey Makedon',
        'Albania': 'Arnavut', 'Kosovo': 'Kosovalı', 'Georgia': 'Gürcü', 'Iran': 'İranlı', 'Peru': 'Perulu', 'Ecuador': 'Ekvadorlu',
        'DR Congo': 'Kongolu', 'Mali': 'Malili', 'Gabon': 'Gabonlu', 'Tunisia': 'Tunuslu', 'Cape Verde': 'Yeşil Burunlu',
        'Montenegro': 'Karadağlı', 'Hungary': 'Macar', 'Scotland': 'İskoç', 'Wales': 'Galli', 'Australia': 'Avustralyalı',
        'Canada': 'Kanadalı', 'Venezuela': 'Venezuelalı', 'Paraguay': 'Paraguaylı', 'Burkina Faso': 'Burkinalı', 'Guinea': 'Gineli'}
oyna = A[A.minutes_played > 0].groupby(['player_club_id', 'player_id']).size().reset_index(name='mac')
for c in BUYUK:
    kadro = oyna[oyna.player_club_id == c]
    for ulke, sifat in ULKE.items():
        k = kadro[kadro.player_id.map(uyruk) == ulke]
        soru(f'tm-ku-{c}-{ulke[:3].lower()}', f'{BUYUK[c][1]} forma giymiş bir {sifat} futbolcu', k.player_id,
             k.set_index('player_id').mac.to_dict(), mn=4)

# 6) İki büyük kulüpte de oynamış
bk = list(BUYUK)
for i in range(len(bk)):
    for j in range(i + 1, len(bk)):
        a, b = bk[i], bk[j]
        ia = set(oyna[oyna.player_club_id == a].player_id); ib = set(oyna[oyna.player_club_id == b].player_id)
        # yalnızca 2012+ resmi maç kaydı: transfer tablosu araya başka kulüp girenleri kaçırıyor
        soru(f'tm-kk-{a}-{b}', f'Hem {BUYUK[a][0]} hem {BUYUK[b][0]} formasıyla resmi maça çıkmış bir futbolcu', ia & ib)

# 7) Teknik direktörler (maç kayıtlarından)
UNLU_HOCA = {'José Mourinho': 6, 'Fernando Santos': 5, 'Ole Gunnar Solskjaer': 5, 'Roberto Mancini': 4, 'Cesare Prandelli': 3,
             'Jorge Jesus': 3, 'Dick Advocaat': 2, 'Vítor Pereira': 2, 'Slaven Bilic': 2, 'Giovanni van Bronckhorst': 3,
             'Domenico Tedesco': 2, 'Phillip Cocu': 2, 'Vahid Halilhodzic': 3, 'Shota Arveladze': 2, 'Şenol Güneş': 4,
             'Igor Tudor': 2, 'Domènec Torrent': 2,
             # Türk taraftar gözünden: kulübün simge hocaları
             'Fatih Terim': 10, 'Okan Buruk': 7, 'Sergen Yalçın': 4, 'Aykut Kocaman': 3, 'İsmail Kartal': 2, 'Abdullah Avcı': 3, 'Ersun Yanal': 2}
for c in BUYUK:
    h = pd.concat([G[G.home_club_id == c].home_club_manager_name, G[G.away_club_id == c].away_club_manager_name]).dropna()
    cnt = h.map(ad).value_counts()   # yazım farklarını (Günes/Güneş) birleştirerek say
    cnt = cnt[cnt >= 3]   # vekil hocaları eler
    if 3 <= len(cnt):
        # maç sayısı tek başına ünü ölçmez: kısa kalan dünyaca ünlü hocalara katsayı
        w = {k: (1 + math.log1p(v)) ** 1.5 * UNLU_HOCA.get(k, 1) for k, v in cnt.items()}
        SORULAR.append((f'tm-hoca-{c}', f'{BUYUK[c][2]} çalıştırmış bir teknik direktör', DONEM, puanla(w)))

# 8) Bonservis
TRF = T[T.transfer_fee.fillna(0) > 0]
for c in BUYUK:
    al = TRF[(TRF.to_club_id == c) & (TRF.transfer_fee >= 7e6)]
    soru(f'tm-al7-{c}', f'{BUYUK[c][0]}\'ın en az 7 milyon € bonservis ödediği bir futbolcu'.replace("Fenerbahçe'ın", "Fenerbahçe'nin").replace("Trabzonspor'ın", "Trabzonspor'un"),
         al.player_id, (al.groupby('player_id').transfer_fee.max() / 1e6).to_dict(), n='1993–2026')
sat = TRF[TRF.from_club_id.isin(P[P.current_club_domestic_competition_id == 'TR1'].current_club_id.unique()) |
          TRF.from_club_id.isin([GS, FB, BJK, TS])]
sat = TRF[TRF.from_club_id.isin(set(pd.read_csv(D / 'clubs.csv.gz').query("domestic_competition_id=='TR1'").club_id)) & (TRF.transfer_fee >= 15e6)]
soru('tm-sat15', 'Bir Türk kulübünden en az 15 milyon € bonservisle satılmış bir futbolcu', sat.player_id,
     (sat.groupby('player_id').transfer_fee.max() / 1e6).to_dict(), n='1993–2026')

# 9) Süper Lig'de oynamış, piyasa değeri bir dönem 50 milyon €'yu aşmış
pv = pd.read_csv(D / 'player_valuations.csv.gz')
tepe = pv.groupby('player_id').market_value_in_eur.max()
yildiz = [p for p in tr_mac.index if tepe.get(p, 0) >= 50e6]
soru('tm-sl50m', "Süper Lig'de forma giymiş, piyasa değeri bir dönem 50 milyon €'yu aşmış bir futbolcu", yildiz)

# --- yaz
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# Doksan · Transfermarkt veri setinden üretilen sorular (dcaribou/transfermarkt-datasets)\n')
    f.write('# Puan: piyasa değeri × Süper Lig maç sayısı × soruya katkı → log ölçek. Elle düzeltilebilir.\n\n')
    for id_, q, n, r in SORULAR:
        f.write(f'## {id_} | {q} | {n}\n')
        for nm, sc in sorted(r.items(), key=lambda x: x[1]):
            f.write(f'{nm} = {sc}\n')
        f.write('\n')
print(f'{len(SORULAR)} soru → {OUT}')

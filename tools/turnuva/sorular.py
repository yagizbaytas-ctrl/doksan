# Oyuncu kümeleri: id -> (soru, not, {qid: ilgi})
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
import datetime
for k in K.values():
    if not k['tr']: k['tr']=re.sub(r' \(.*','',k['trw']) or re.sub(r' \(.*','',k['enw'])
    if not k['en']: k['en']=re.sub(r' \(.*','',k['enw']) or k['tr']
W=[g for g in G if not g['og'] and g['q']]
S={}
def say(f): return dict(collections.Counter(g['q'] for g in W if f(g)))
def en(d,m): return {q:c for q,c in d.items() if c>=m}
eu=say(lambda g:g['t'][0]=='e');dk=say(lambda g:g['t'][0]=='w')
E="Avrupa Şampiyonası";D="Dünya Kupası"
S['eu-gol4']=(f"{E} tarihinde en az 4 gol atmış bir futbolcu","1960–2024",en(eu,4))
kr={}
for t in{g['t'] for g in W if g['t'][0]=='e'}:
    c=say(lambda g:g['t']==t);m=max(c.values());kr.update({q:m for q in c if c[q]==m})
S['eu-kral']=(f"Bir {E}'nda en çok gol atan oyuncu olmuş bir futbolcu","1960–2024 · aynı gol sayısında birinciliği paylaşanlar dahil",kr)
h=collections.Counter((g['q'],g['date']) for g in W if g['t'][0]=='e')
S['eu-hat']=(f"{E}'nda hat-trick yapmış bir futbolcu","1960–2024",{q:c for (q,d),c in h.items() if c>=3})
TRK=('Turkey','Türkiye')
S['eu-tr']=(f"Türkiye'nin {E}'nda gol atmış bir oyuncusu","1996–2024 · bütün turnuvalar",say(lambda g:g['t'][0]=='e' and g['team'] in TRK))
S['iki2']=(f"Hem {D}'nda hem {E}'nda en az 2'şer gol atmış bir futbolcu","1930–2026",{q:min(eu[q],dk[q]) for q in eu if eu[q]>=2 and dk.get(q,0)>=2})
for y,m in((2004,1),(2008,1),(2012,1),(2020,2),(2024,2)):
    S[f'eu{y}gol']=(f"Euro {y}'"+{2004:'te',2008:'de',2012:'de',2020:'de',2024:'te'}[y]+(' gol atmış' if m==1 else ' en az 2 gol atmış')+' bir futbolcu',{2020:'2021 yazında oynanan turnuva'}.get(y,''),en(say(lambda g:g['t']==f'e{y}'),m))
S['eu-kk']=(f"{E}'nda kendi kalesine gol atmış bir futbolcu","1960–2024",dict(collections.Counter(g['q'] for g in G if g['og'] and g['t'][0]=='e' and g['q'])))
S['dk-kk']=(f"{D}'nda kendi kalesine gol atmış bir futbolcu","1990–2026",dict(collections.Counter(g['q'] for g in G if g['og'] and g['t'][0]=='w' and g['t']>='w1990' and g['q'])))
def cok(t,m):
    d=collections.defaultdict(set)
    for g in W:
        if g['t'][0]==t:d[g['q']].add(g['t'])
    return {q:len(x) for q,x in d.items() if len(x)>=m}
S['dk-3tur']=(f"En az 3 farklı {D}'nda gol atmış bir futbolcu","1930–2026",cok('w',3))
for y,m in((2026,2),(2022,2),(2014,2),(2010,2),(2002,2),(1998,2)):
    S[f'dk{y}gol']=(f"{y} {D}'nda en az {m} gol atmış bir futbolcu","",en(say(lambda g:g['t']==f'w{y}'),m))
for u,k,m,ad in(('Brazil','bra',4,'Brezilya'),('Argentina','arg',3,'Arjantin'),('Germany','ger',4,'Almanya'),('England','eng',2,'İngiltere'),('Netherlands','ned',2,'Hollanda'),('France','fra',3,'Fransa')):
    S[f'dkg-{k}']=(f"{D}'nda {ad} adına en az {m} gol atmış bir futbolcu","1930–2026"+(' · Batı Almanya dahil' if k=='ger' else ''),en(say(lambda g:g['t'][0]=='w' and g['team']==u),m))
AF='Algeria,Angola,Cameroon,Cape Verde,DR Congo,Egypt,Ghana,Ivory Coast,Morocco,Nigeria,Senegal,South Africa,Togo,Tunisia'.split(',')
S['dk-afr']=(f"{D}'nda gol atmış bir Afrikalı futbolcu","Afrika takımları adına · en az 2 gol · 1930–2026",en(say(lambda g:g['t'][0]=='w' and g['team'] in AF),2))
def yas(g):
    d=K[g['q']]['d']
    if not re.match(r'\d{4}-\d\d-\d\d',d) or d.endswith('01-01'):return None
    a=datetime.date.fromisoformat(d);b=datetime.date.fromisoformat(g['date']);return b.year-a.year-((b.month,b.day)<(a.month,a.day))
S['dk-genc']=(f"20 yaşına girmeden {D}'nda gol atmış bir futbolcu","1930–2026",say(lambda g:g['t'][0]=='w' and (yas(g) or 99)<20))
S['dk-35']=(f"35 yaşında ya da daha yaşlıyken {D}'nda gol atmış bir futbolcu","1930–2026",say(lambda g:g['t'][0]=='w' and (yas(g) or 0)>=35))
DOGUMSUZ=sorted({(g['ad'],g['t'],K[g['q']]['d']) for g in W if g['t'][0]=='w' and yas(g) is None})
# jfjelstul: erkekler, isim eşleme
rd=lambda f:[x for x in csv.DictReader(open(V+f'/wc_{f}.csv')) if "Women" not in x.get('tournament_name','')]
def oy(x):
    a=(x['given_name']+' '+x['family_name']).replace('not applicable','').strip();t='w'+x['tournament_id'][3:]
    return esle(a,t,{'West Germany':'Germany','Soviet Union':'Russia'}.get(x['team_name'],x['team_name'])) , a
yok=collections.Counter()
def topla(rows):
    c=collections.Counter()
    for x in rows:
        q,a=oy(x)
        if q:c[q]+=1
        else:yok[(a,x['tournament_id'],x['team_name'])]+=1
    return dict(c)
S['dk-penkac']=(f"{D}'nda penaltı atışlarında topu gole çeviremeyen bir futbolcu","Maç sonu seri penaltılar · 1982–2022",topla([x for x in rd('penalty_kicks') if x['converted']=='0']))
S['dk-kirmizi']=(f"{D}'nda kırmızı kart görmüş bir futbolcu","2002–2022 · ikinci sarıdan atılanlar dahil",topla([x for x in rd('bookings') if x['sending_off']=='1' and x['tournament_id']>='WC-2002']))
# en az 4 kadro: Wikidata + 2022 veri tabanından
for x in rd('squads'):
    if x['tournament_id']=='WC-2022':
        q,a=oy(x)
        if q:TK['w2022'].add(q)
        else:yok[(a,'kadro',x['team_name'])]+=1
c=collections.Counter(q for t in TK if t[0]=='w' for q in TK[t])
S['dk-4kadro']=(f"En az 4 {D}'nın kadrosunda yer almış bir futbolcu","1930–2026 · oynamasa da sayılır",{q:n_ for q,n_ in c.items() if n_>=4})
def kadro(t,team): return {q:1 for q in TK[t] if uy(q,team) and 'player' not in K[q]['m']}
for i,t,team,q in(('por2016','e2016','Portugal',"Euro 2016'yı kazanan Portekiz kadrosundan bir oyuncu"),('esp2012','e2012','Spain',"Euro 2012'yi kazanan İspanya kadrosundan bir oyuncu"),('esp2008','e2008','Spain',"Euro 2008'i kazanan İspanya kadrosundan bir oyuncu"),
  ('fra2000','e2000','France',"Euro 2000'i kazanan Fransa kadrosundan bir oyuncu"),('ger1996','e1996','Germany',"Euro 96'yı kazanan Almanya kadrosundan bir oyuncu"),('den1992','e1992','Denmark',"Tatilden dönüp Euro 92'yi kazanan Danimarka kadrosundan bir oyuncu"),('ned1988','e1988','Netherlands',"Euro 88'i kazanan Hollanda kadrosundan bir oyuncu"),
  ('bra1994','w1994','Brazil',"1994 Dünya Kupası'nı kazanan Brezilya kadrosundan bir oyuncu"),('ger1990','w1990','Germany',"1990 Dünya Kupası'nı kazanan Batı Almanya kadrosundan bir oyuncu"),('arg1986','w1986','Argentina',"1986 Dünya Kupası'nı kazanan Arjantin kadrosundan bir oyuncu"),('ita1982','w1982','Italy',"1982 Dünya Kupası'nı kazanan İtalya kadrosundan bir oyuncu"),
  ('tr2000squad','e2000','Turkey',"Çeyrek final oynayan Türkiye'nin Euro 2000 kadrosundan bir oyuncu"),('tr2016squad','e2016','Turkey',"Türkiye'nin Euro 2016 kadrosundan bir oyuncu")):
    S[i]=(q,'',kadro(t,team))

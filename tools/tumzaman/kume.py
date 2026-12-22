# "2012–2026" sınırlı soruların tüm zamanlar cevap kümeleri → kume.json
#   python3 -I tools/tumzaman/kume.py   (veri klasörü: temel.py içindeki D)
import sys,os;H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H)
from temel import *
S={};NOT={};SORU={}
TZ="Tüm zamanlar · 2026'ya kadar"
KD={c:kadro(c) for c in WK}
def koy(i,d,no=TZ,q=None):
    S[i]={str(k):float(v) for k,v in d.items()};NOT[i]=no
    if q:SORU[i]=q
WAD={"Cote d'Ivoire":'Ivory Coast','Türkiye':'Turkey','Korea, South':'South Korea','Bosnia-Herzegovina':'Bosnia and Herzegovina'}
MILLI={}   # Wikidata'daki A milli takım maçları: {kişi: {ülke: maç}}; bölge takımları sayılmaz
for f in glob.glob(D+'mt*/*.csv'):
    for x in csv.DictReader(open(f)):
        u=re.sub(r"\s*(men's )?national.*",'',x['tl'])
        if u not in('Galicia','Catalonia','Basque Country','Guadeloupe','Martinique','Yugoslavia','Serbia and Montenegro','Czechoslovakia','Soviet Union','Turkey A2'):
            u={'West Germany':'Germany','East Germany':'Germany'}.get(u,u);d=MILLI.setdefault(x['p'].split('/')[-1],{});d[u]=max(d.get(u,0),int(float(x['m'])) if re.match(r'[\d.]+$',x['m'] or '') else 0)
MILLI={q:{u for u,m in d.items() if m==max(d.values()) or not m} for q,d in MILLI.items()}   # iki ülke için oynamışsa çok oynadığı (maç sayısı yazmayan ülke de kalır)
def spor_ok(k,ulke):   # milli takımı biliniyorsa o belirler (Ümit Davala Alman sayılmaz)
    q=k if isinstance(k,str) else TMQ.get(k);u=WAD.get(ulke,ulke)
    if MILLI.get(q):return u in MILLI[q]
    sp=AY.get(q,{}).get('spor','');return not sp or u in sp
def uy_ok(k,u):
    if not spor_ok(k,ULK[u]):return False
    q=k if isinstance(k,str) else TMQ.get(k)
    if MILLI.get(q):return True
    a=AY.get(q,{});tk=(a.get('spor','')+'/'+a.get('milli',''))
    if uyruk(k) is not None:return uyruk(k)==ULK[u]
    if u in('eng','wal'):return ULK[u] in tk
    return KODU[u] in WD.get(q,{'uy':()})['uy']
AY={}
for f in glob.glob(D+'ay/*.csv'):
    for x in csv.DictReader(open(f)):AY[x['p'].split('/')[-1]]=x
# --- iki kulüp + kulüpte uyruk ---
CIFT={'realbarca':(418,131),'milaninter':(5,46),'gsfb':(141,36)}
for p in BANKA:
    i=p['id'];m=re.match(r'(?:eu|tm)-(?:kk|tk)-(\d+)-(\d+)$',i)
    if m and i!='tm-kk-141-36':CIFT[i]=(int(m[1]),int(m[2]))
    m=re.match(r'(?:eu|tm)-ku-(\d+)-(.+)$',i)
    if m:koy(i,{k:v for k,v in KD[int(m[1])].items() if uy_ok(k,m[2])})
for i,(a,b) in CIFT.items():koy(i,{k:min(KD[a][k],KD[b][k]) for k in KD[a] if k in KD[b]})
# --- takım arkadaşları ---
SZ=P[P.nb_on_pitch>0].groupby(['team_id','y','player_id']).nb_on_pitch.sum()
for p in BANKA:
    m=re.match(r'ta-(\d+)-(\d+)$',p['id'])
    if not m:continue
    pid,c=int(m[1]),int(m[2]);r=collections.Counter();s=SZ.loc[c];me=s.xs(pid,level='player_id') if pid in s.index.get_level_values(1) else pd.Series(dtype=float);Y={int(y):int(v) for y,v in me.items() if v>=10};kl=str(pr.position.get(pid)).startswith('Goal')
    for y,v in Y.items():
        if y>=2012:continue
        for k,u in s.loc[y].items():
            if k!=pid and min(u,v)>=10 and not(kl and str(pr.position.get(k)).startswith('Goal')):r[int(k)]+=min(u,v)
    if Y and min(Y)<2012:
        for q,(mm,b,e) in WK[c].items():   # sezon verisinde eksik kalanlar: kulüpteki yılları en az bir sezon çakışanlar
            k=anahtar(q)
            if k!=pid and k not in r and mm and mm>=20 and b and WD[q]['d'] and min(e or b+1,2012)-max(b,min(Y),int(WD[q]['d'][:4])+18)>=1 and not(kl and 'goalkeeper' in AY.get(q,{}).get('mevki','')):r[k]=20
        koy(p['id'],r,"Tüm zamanlar · ikisi de aynı sezon en az 10 maç oynamış")
    else:koy(p['id'],{},'en az 10 maç birlikte')
# --- ligde uyruk ---
sa=pd.read_csv(D+'team_competitions_seasons.csv',low_memory=False);LU=set(zip(sa.competition_id,sa.club_id,sa.season_id))
ULKE={'jpn':'Japan','kor':'Korea, South','egy':'Egypt','usa':'United States','nor':'Norway','mar':'Morocco','tur':'Türkiye','pol':'Poland','alb':'Albania','bos':'Bosnia-Herzegovina','eng':'England','ita':'Italy','arg':'Argentina'}
for p in BANKA:
    m=re.match(r'lu-([A-Z0-9]+)-(...)$',p['id'])
    if not m:continue
    lig,u=m[1],m[2];r=collections.Counter()
    for k,v in P[(P.competition_id==lig)&(P.nb_on_pitch>0)].groupby('player_id').nb_on_pitch.sum().items():
        if spor_ok(int(k),ULKE[u]) and (uyruk(int(k))==ULKE[u] or MILLI.get(TMQ.get(int(k)))):r[int(k)]=int(v)
    f=D+f'sg/{p["id"]}.csv'
    if os.path.exists(f):
        for x in csv.DictReader(open(f)):
            q=x['p'].split('/')[-1];k=int(x['tm']) if x['tm'].isdigit() else q
            if isinstance(k,str) and x['d'][:4]>'1980':continue   # kadın futbolcular ve kaydı eksik olanlar
            g=lambda s:int(s[:4]) if re.match(r'\d{4}-',s or '') else None
            WD.setdefault(q,{'tm':k if isinstance(k,int) else None,'sl':int(x['sl']),'d':x['d'][:10],'uy':set()});TMQ.setdefault(k,q)
            if not spor_ok(k,ULKE[u]) or (isinstance(k,int) and uyruk(k) not in(None,ULKE[u]) and not MILLI.get(q)):continue
            b,e=g(x['s']),g(x['e']);mm=int(float(x['m'])) if re.match(r'[\d.]+$',x['m'] or '') else None
            if b is None or k in r:continue
            if not any((lig,int(x['ct']),y) in LU for y in range(b,max(e or b+1,b+1))):continue
            if mm or (mm is None and int(x['sl'])>=8 and not(isinstance(k,int) and k in SIL and SIL[k]<=b and b>=1996)):r[k]=mm or 5
    koy(p['id'],r)
# --- bonservis ---
t=pd.read_csv(D+'transfer_history.csv',low_memory=False);t=t[t.transfer_date.astype(str)<'2012-07-01']
def tr(i,d,no="Tüm zamanlar · 2025 sonuna kadar"):
    r=collections.Counter()
    for k,v in d.groupby('player_id').transfer_fee.max().items():r[int(k)]=v/1e6
    koy(i,r,no)
for i,c in dict(rma=418,bar=131,che=631,mun=985,mci=281,liv=31,ars=11,psg=583,juv=506,bay=27,atm=13).items():
    e=float(re.search(r'en az (\d+) milyon',BID['tr-'+i]['q'])[1]);tr('tr-'+i,t[(t.to_team_id==c)&(t.transfer_fee>=e*1e6)])
mv_=pr.position.astype(str);tr('tr-100',t[t.transfer_fee>=1e8])
tr('tr-kaleci',t[(t.transfer_fee>=2e7)&t.player_id.map(lambda k:mv_.get(k,'').startswith('Goal'))]);tr('tr-defans',t[(t.transfer_fee>=5.5e7)&t.player_id.map(lambda k:mv_.get(k,'').startswith('Def'))])
tr('fbd-satis',t[(t.from_team_id==36)&(t.transfer_fee>=5e6)],"Tüm zamanlar · 2025–26 sonuna kadar")
tm15=BID.get('tm-sat15')
if tm15:e=float(re.search(r'(\d+) milyon',tm15['q'])[1]);tr('tm-sat15',t[t.from_team_id.isin(set(sa[sa.competition_id=='TR1'].club_id))&(t.transfer_fee>=e*1e6)])
tr1=set(P[(P.competition_id=='TR1')&(P.nb_on_pitch>0)].player_id);koy('tm-sl50m',{k:1 for k in tr1 if mv.get(k,0)>50})
# --- lig, yaş, boy ---
B5=['GB1','ES1','IT1','L1','FR1'];X=P[(P.nb_on_pitch>0)]
def say(d,e):return {int(k):v for k,v in d.items() if v>=e}
L5=X[X.competition_id.isin(B5)];koy('lg-4',say(L5.groupby('player_id').competition_id.nunique(),4),"İngiltere, İspanya, İtalya, Almanya, Fransa · tüm zamanlar")
koy('lg-3gol',say(X[X.competition_id.isin(B5[:3])&(X.goals>0)].groupby('player_id').competition_id.nunique(),3))
koy('lg-pl4',say(X[(X.competition_id=='GB1')&(X.goals>0)].groupby('player_id').team_id.nunique(),4),"1992'den 2026'ya kadar")
koy('lg-tr5',say(X[(X.competition_id=='TR1')&(X.goals>0)].groupby('player_id').team_id.nunique(),5))
d=X[X.competition_id=='GB1'].groupby('player_id').goals.sum();koy('mv-def-pl',{int(k):v for k,v in d.items() if v>=15 and mv_.get(k,'').startswith('Def')},"1992'den 2026'ya kadar")
koy('mv-cl20',say(X[X.competition_id=='CL'].groupby('player_id').goals.sum(),20),"1992'den 2026'ya kadar · ön elemeler hariç")
db=pd.to_datetime(pr.date_of_birth,errors='coerce')
z=L5[L5.y<2012].groupby(['player_id','y']).nb_on_pitch.sum();koy('ys-40',{int(k):m for (k,y),m in z.items() if k in db.index and pd.notna(db[k]) and (pd.Timestamp(int(y)+1,1,1)-db[k]).days/365.25>=40})
h=pd.to_numeric(pr.height,errors='coerce');TT=X[X.competition_id.isin(B5+['TR1','CL'])].groupby('player_id').nb_on_pitch.sum()
koy('by-uzun',{int(k):TT[k] for k,v in h.items() if 200<=v<215 and TT.get(k,0)>=5});koy('by-kisa',{int(k):TT[k] for k,v in h.items() if 150<=v<=166 and TT.get(k,0)>=50},'Tüm zamanlar · Transfermarkt boyu')
# --- doğum yeri ---
UST=B5+['TR1','CL','EL','UEFA','NL1','PO1'];T=X[X.competition_id.isin(UST)].groupby('player_id').nb_on_pitch.sum();SON=X[X.competition_id.isin(UST)].groupby('player_id').y.max()
sehir=dict(paris=['Paris'],londra=['London'],saopaulo=['São Paulo','Sao Paulo'],rio=['Rio de Janeiro'],buenosaires=['Buenos Aires','Ciudad Autónoma de Buenos Aires'],amsterdam=['Amsterdam'],berlin=['Berlin','West-Berlin'],rosario=['Rosario'],istanbul=['Istanbul','İstanbul'],izmir=['Izmir','İzmir'],madrid=['Madrid'],barselona=['Barcelona'],lizbon=['Lisboa','Lisbon'],marsilya=['Marseille'],montevideo=['Montevideo'])
UD="Tüm zamanlar · üst düzey liglerde uzun süre oynamış"
for s,v in sehir.items():
    r={int(k):T[k] for k in pr.index[pr.place_of_birth.isin(v)] if T.get(k,0)>=150}
    f=D+f'sg/dg-{s}.csv'
    for x in csv.DictReader(open(f)) if os.path.exists(f) else []:
        q=x['p'].split('/')[-1];k=int(x['tm']) if x['tm'].isdigit() else q
        if x['tm'].isdigit() and int(x['sl'])>=(16 if s in('istanbul','izmir') else 24) and '1880'<x['d'][:4]<'1980' and k not in r and not(isinstance(k,int) and k in pr.index and isinstance(pr.place_of_birth[k],str) and pr.place_of_birth[k] not in v and s!='istanbul'):
            r[k]=100;WD.setdefault(q,{'tm':k if isinstance(k,int) else None,'sl':int(x['sl']),'d':x['d'][:10],'uy':set()})
    koy('dg-'+s,r,UD)
NT=pd.read_csv(D+'player_national_performances.csv',usecols=['player_id','team_id','matches']);NT=NT[NT.matches>0]
NT['u']=NT.player_id.map(SUY).replace('Turkey','Türkiye')
MOD=NT.groupby('team_id').u.agg(lambda x:x.value_counts().index[0] if x.notna().any() else '');BUY=NT.groupby('team_id').matches.max();EN=BUY.groupby(MOD).max();NT['ad']=NT.team_id.map({t:MOD[t] if BUY[t]>=45 and BUY[t]==EN[MOD[t]] and MOD[t] not in('Martinique','Guadeloupe') else '' for t in MOD.index})   # 45+ maçlı en kalabalık takım: A milli takım
DP['sehir']=DP.city_of_birth.astype(str).str.strip();DP['ulk']=DP.country_of_birth.replace('East Germany (GDR)','Germany');g_=DP[DP.ulk.notna()].groupby('sehir').ulk;SEH={c:x.value_counts().index[0] for c,x in g_ if x.value_counts(normalize=True).iloc[0]>=.75}   # şehir → ülke
DOG={k:SEH.get(re.sub(r'\s*\(.*','',str(v))) for k,v in pr.place_of_birth.items()}
for s,(u,yok) in dict(fra=('France',()),ger=('Germany',('East Germany',)),ned=('Netherlands',()),eng=('England',()),bra=('Brazil',()),spa=('Spain',()),bel=('Belgium',())).items():
    r={}
    for k,ad in zip(NT.player_id,NT.ad):
        if DOG.get(k)==u and ad and ad!=u and T.get(k,0)>=150:r[int(k)]=T[k]
    for q,x in AY.items():
        if q not in WD or WD[q]['sl']<18 or not '1900'<WD[q]['d'][:4]<'1985':continue
        sp=x.get('spor','');k=anahtar(q)
        if sp and u not in sp and ((x.get('dogum')==u) if u!='England' else DOG.get(k)==u):r.setdefault(k,100)
    koy('dm-'+s,r,UD)
# --- teknik direktörler ---
for c in(141,36,114,449):
    r={}
    for e in 'ab':
        f=D+f'sg/hoca-{c}{e}.csv'
        for x in csv.DictReader(open(f)) if os.path.exists(f) else []:
            q=x['p'].split('/')[-1];r[q]=1;WD.setdefault(q,{'tm':None,'sl':int(x['sl']),'d':x['d'][:10],'uy':set()});AY.setdefault(q,x)
    koy(f'tm-hoca-{c}',r,TZ+(' · geçici görev yapanlar dahil'))
json.dump({'S':S,'NOT':NOT,'SORU':SORU,'WD':{q:[v['tm'],v['sl'],v['d']] for q,v in WD.items()}},open(D+'kume.json','w'),ensure_ascii=False)
if __name__=='__main__':
    print(len(S),'soru');tm={int(k) for d in S.values() for k in d if k.isdigit()};print('TM kişi',len(tm),'WD eşi yok',len(tm-set(TMQ)))
    json.dump(sorted(tm-set(TMQ)),open(D+'eksiktm.json','w'));json.dump(sorted({(TMQ.get(int(k)) if k.isdigit() else k) for d in S.values() for k in d}-{None}),open(D+'qs2.json','w'))
    for i in S:
        if not re.search('-kk-|-tk-|-ku-',i):print(i,len(BID[i]['a']),len(S[i]))
    # kişi tablosu: ad, uyruk, doğum, en yüksek piyasa değeri
    t_=tm|set(DP.index);json.dump({str(k):{'ad':ad0(k),'u':uyruk(k),'d':str(DP.date_of_birth.get(k) or (pr.date_of_birth.get(k) if k in pr.index else '') or '')[:10],'mv':round(mv.get(k,0),1)} for k in t_ if isinstance(ad0(k),str)},open(D+'kisi.json','w'),ensure_ascii=False)

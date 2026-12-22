import pandas as pd,csv,glob,os,re,collections,json,math,unicodedata
D='/home/user/tumzaman/'
def n(s):
    s=re.sub(r"(?<=\w)['’`](?=\w)",'',s or '').translate(str.maketrans({'ı':'i','İ':'i','ø':'o','Ø':'o','ł':'l','Ł':'l','đ':'d','Đ':'d','ð':'d','þ':'th','æ':'ae','ß':'ss','ə':'a'})).lower()
    return ' '.join(re.sub(r'[^a-z0-9]+',' ',''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))).split())
P=pd.read_pickle(D+'P.pkl')
P=P[~P.competition_name.astype(str).str.contains(r'riendl|U1\d|U2\d|Youth|Reserve|Primavera',regex=True)]
pr=pd.read_csv(D+'player_profiles.csv',low_memory=False,usecols=['player_id','player_name','date_of_birth','citizenship','place_of_birth','country_of_birth','main_position','position','height']).drop_duplicates('player_id').set_index('player_id')
SAD={i:re.sub(r'\s*\(\d+\)$','',str(x)) for i,x in pr.player_name.items()}
SUY={i:str(x).split('  ')[0].strip() for i,x in pr.citizenship.items()}
# salimt: (kulüp)->{tm:maç}
SM=P[P.nb_on_pitch>0].groupby(['team_id','player_id']).nb_on_pitch.sum()
SIL=P.groupby('player_id').y.min().to_dict()
# dcaribou
DP=pd.read_csv('/home/user/tmdata/players.csv.gz',usecols=['player_id','name','country_of_citizenship','highest_market_value_in_eur','date_of_birth','city_of_birth','country_of_birth','position']).set_index('player_id')
DA=pd.read_csv('/home/user/tmdata/appearances.csv.gz',usecols=['player_id','player_club_id','competition_id','goals','assists','minutes_played','date','game_id']);DA=DA[DA.minutes_played>0]
DM=DA.groupby(['player_club_id','player_id']).size()
MV=pd.read_csv(D+'player_latest_market_value.csv');mv=(DP.highest_market_value_in_eur.fillna(0)/1e6).to_dict()
# wikidata
WD={};WK=collections.defaultdict(dict)
for f in glob.glob(D+'wd/k*.csv'):
    c=int(os.path.basename(f)[1:-4])
    for x in csv.DictReader(open(f)):
        q=x['p'].split('/')[-1];WD[q]={'tm':int(x['tm']) if x['tm'].isdigit() else None,'sl':int(x['sl']),'d':x['d'][:10],'uy':set(u for u in x['uy'].split('/') if u.isalpha())}
        f_=lambda s:int(float(s)) if re.match(r'-?[\d.]+$',s or '') else None
        WK[c][q]=(f_(x['mac']),f_(x['bas']),f_(x['son']))
TMQ={v['tm']:q for q,v in WD.items() if v['tm']}
def anahtar(q):return WD[q]['tm'] or q
def kadro(c,es=5):
    """kulüpte resmi maça çıkmış oyuncular: anahtar -> maç"""
    r=collections.Counter()
    for M in(SM,DM):
        if c in M.index.get_level_values(0):
            for p,v in M.loc[c].items():
                if M is DM and v<=2 and int(p) in SIL and int(p) not in r:continue   # tek maçlık kulüp hatası (diğer kaynakta yok)
                r[int(p)]=max(r[int(p)],int(v))
    for q,(m,b,s) in WK[c].items():
        if c in(985,281,31,631,11,148) and b and 1939<=b<=1945 and (s or b)<=1946:continue   # savaş yıllarının konuk oyuncuları: resmi maç değil
        k=anahtar(q)
        if m is not None and m>0:r[k]=max(r[k],m,15 if (b or 0)>=2026 else 0)   # bu sezonun transferleri
        elif m is None and k not in r and WD[q]['sl']>=es and WD[q]['d']:
            y=int(WD[q]['d'][:4])
            if (b is None and y>=1965) or (b or 0)>=2012:continue
            if isinstance(k,int) and k in DP.index and (b or 0)>=2004:continue
            if isinstance(k,int) and k in SIL and SIL[k]<=(b or 9999) and (b or 9999)>=1996:continue   # tüm kariyeri veride var, bu kulüpte maçı yok
            if b and s and b==s and y>1975 and b-y<=19:continue
            if y and b and b-y<=16 and (not s or s-y<=19):continue   # altyapı
            r[k]=1
    return r
def ad0(k):
    if isinstance(k,int):
        if k in DP.index and isinstance(DP.name[k],str):return DP.name[k]
        if k in SAD:return SAD[k]
    return k

KODU={'net':'NL','por':'PT','nig':'NG','fra':'FR','arg':'AR','ger':'DE','spa':'ES','bel':'BE','col':'CO','cot':'CI','rom':'RO','sen':'SN','ser':'RS','mor':'MA','bra':'BR','cam':'CM','eng':'GB','gha':'GH','cro':'HR','gre':'GR','slo':'SK','wal':'GB','tür':'TR'}
ULK={'net':'Netherlands','por':'Portugal','nig':'Nigeria','fra':'France','arg':'Argentina','ger':'Germany','spa':'Spain','bel':'Belgium','col':'Colombia','cot':"Cote d'Ivoire",'rom':'Romania','sen':'Senegal','ser':'Serbia','mor':'Morocco','bra':'Brazil','cam':'Cameroon','eng':'England','gha':'Ghana','cro':'Croatia','gre':'Greece','slo':'Slovakia','wal':'Wales','tür':'Türkiye'}
def uyruk(k):
    if isinstance(k,int):
        if k in DP.index and isinstance(DP.country_of_citizenship[k],str):return {'Turkey':'Türkiye'}.get(DP.country_of_citizenship[k],DP.country_of_citizenship[k])
        if k in SUY and SUY[k]!='nan':return {'Turkey':'Türkiye'}.get(SUY[k],SUY[k])
    return None
BANKA=json.loads(re.search(r'<script id="bankData" type="application/json">(.*?)</script>',open('/home/user/doksan/index.html').read(),re.S).group(1))
BID={p['id']:p for p in BANKA}

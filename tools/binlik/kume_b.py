# kume.py'nin ikinci yarısı (exec ile çalışır): doğum yeri, bonservis, şampiyonluk, kadro, maç, forma numarası, rekorlar
B5=['GB1','ES1','IT1','L1','FR1'];X=P[P.nb_on_pitch>0]
# sezon başına: iki kaynağın büyüğü (salimt 2025–26'yı yarım bırakıyor)
sv=X.groupby(['player_id','competition_id','team_id','y'])[['nb_on_pitch','goals']].sum()
dv=DA.groupby(['player_id','competition_id','player_club_id','y']).agg(nb_on_pitch=('game_id','size'),goals=('goals','sum'));dv.index.names=sv.index.names
MG=pd.concat([sv,dv]).groupby(level=[0,1,2,3]).max().reset_index()
# ---- L) doğum yeri ----
UST=B5+['TR1','CL','EL','UEFA','NL1','PO1'];UST_=set(UST);T=X[X.competition_id.isin(UST)].groupby('player_id').nb_on_pitch.sum()
# salimt'te hiç kaydı olmayan ünlüler (Sneijder, Kluivert, Toni…): kariyerleri Wikidata'dan (binlik/eksik2.py)
EK=pickle.load(open(Y+'eksik.pkl','rb'))['E'];T=T.astype(float).to_dict()
for k,v in EK.items():T[k]=max(T.get(k,0),sum(a if a else 60 for a,_,_ in v['l'].values()))
T=pd.Series(T)
UD='Tüm zamanlar · üst düzey liglerde uzun süre oynamış'
SEHIR={'liverpool':(['Liverpool','Whiston','Bootle','Kirkby','Huyton','Birkenhead','Wallasey','Southport','St Helens','Saint Helens','Prescot'],"Liverpool ve çevresinde (Merseyside)",24),
'manchester':(['Manchester','Salford','Bury','Stockport','Bolton','Oldham','Rochdale','Wigan','Ashton-under-Lyne','Wythenshawe','Sale','Altrincham','Tameside','Denton'],"Manchester ve çevresinde",20),
'napoli':(['Napoli','Naples','Castellammare di Stabia','Torre Annunziata','Torre del Greco','Pomigliano d´Arco','Pozzuoli','Frattamaggiore','Cercola','Portici','Nola','Vico Equense'],"Napoli ve çevresinde",20),
'roma':(['Roma','Rome'],"Roma'da",22),'milano':(['Milano','Milan'],"Milano'da",20),'rotterdam':(['Rotterdam'],"Rotterdam'da",22),'munih':(['München','Munich'],"Münih'te",20),'abidjan':(['Abidjan'],"Abidjan'da",20),
'ankara':(['Ankara'],"Ankara'da",16),'trabzon':(['Trabzon'],"Trabzon'da",16),'bursa':(['Bursa'],"Bursa'da",16)}
for s,(v,q,esl) in SEHIR.items():
    r={int(k):T[k] for k in pr.index[pr.place_of_birth.isin(v)] if T.get(k,0)>=(75 if s in('trabzon','ankara','bursa') else 150) or T.get(k,0)>=20 and mv.get(k,0)>=(5 if s in('trabzon','ankara','bursa') else 12)}
    for f in glob.glob(Y+f'sgd/dg-{s}-*.csv'):
        for x in csv.DictReader(open(f)):
            z=x['p'].split('/')[-1];k=int(x['tm']) if x['tm'].isdigit() else z;dg=x['d'][:4]
            if x['tm'].isdigit() and int(x['sl'])>=esl and '1880'<dg and (dg<'1980' or k not in SIL) and k not in r and not(k in pr.index and isinstance(pr.place_of_birth[k],str) and pr.place_of_birth[k] not in v):
                r[k]=100;WD.setdefault(z,{'tm':k,'sl':int(x['sl']),'d':x['d'][:10],'uy':set()});TMQ.setdefault(k,z)
    koy('dg-'+s,f'{q} doğmuş bir futbolcu',UD,r)
NT=pd.read_csv(D+'player_national_performances.csv',usecols=['player_id','team_id','matches','goals']);NT=NT[NT.matches>0]
NT['u']=NT.player_id.map(SUY).replace('Turkey','Türkiye');MOD=NT.groupby('team_id').u.agg(lambda x:x.value_counts().index[0] if x.notna().any() else '');BUY=NT.groupby('team_id').matches.max();EN=BUY.groupby(MOD).max()
NT['ad']=NT.team_id.map({t:MOD[t] if BUY[t]>=45 and BUY[t]==EN[MOD[t]] and MOD[t] not in('Martinique','Guadeloupe') else '' for t in MOD.index});NA=NT[NT.ad!='']
# ülke: şehir → en çok geçen ülke
DP['sehir']=DP.city_of_birth.astype(str).str.strip();DP['ulk']=DP.country_of_birth.replace('East Germany (GDR)','Germany');SEH={c:x.value_counts().index[0] for c,x in DP[DP.ulk.notna()].groupby('sehir').ulk if x.value_counts(normalize=True).iloc[0]>=.75}
# (salimt'in country_of_birth sütunu aslında uyruk; kullanma)
UAD={'Ivory Coast':"Cote d'Ivoire",'Democratic Republic of the Congo':'DR Congo','Republic of the Congo':'Congo','Turkey':'Türkiye','Kingdom of the Netherlands':'Netherlands','South Korea':'Korea, South','Russian Empire':'Russia'}
DUL={}
for k in T.index:
    u=DP.ulk.get(k) if k in DP.index else None
    if not isinstance(u,str):u=(AY.get(TMQ.get(k),{}).get('dogum') or '').split('/')[0];u=UAD.get(u,u)
    if not u and k in pr.index:u=SEH.get(re.sub(r'\s*\(.*','',str(pr.place_of_birth[k])))
    DUL[k]=u
AFR="Morocco Algeria Tunisia Egypt Libya Senegal Mali Guinea Ghana Nigeria Cameroon Angola Mozambique Gabon Congo Rwanda Burundi Kenya Uganda Tanzania Ethiopia Sudan Somalia Zambia Zimbabwe Namibia Botswana Togo Benin Niger Chad Liberia Gambia Madagascar Mauritania Eritrea".split()+["Cote d'Ivoire",'Sierra Leone','DR Congo','Congo DR','Guinea-Bissau','Cape Verde','Burkina Faso','South Africa','The Gambia','Equatorial Guinea','Central African Republic','Sao Tome and Principe','South Sudan','Zaire']
AVR="France Germany England Italy Spain Portugal Netherlands Belgium Switzerland Austria Denmark Sweden Norway Finland Poland Türkiye Scotland Wales Ireland Croatia Serbia Greece Russia Ukraine Hungary Romania Bulgaria Israel".split()+['Czech Republic','Northern Ireland']
son=NA.groupby('player_id').apply(lambda d:d.loc[d.matches.idxmax(),'ad'],include_groups=False)
def milli(k):   # oynadığı A milli takım
    if k in son.index:return son[k]
    m=MILLI.get(TMQ.get(k)) or ();m=[{v:a for a,v in WAD.items()}.get(u,u) for u in m];return m[0] if len(m)==1 else None
koy('dm-afr',"Afrika'da doğmuş, bir Avrupa ülkesinin milli takımında oynamış bir futbolcu",UD,{int(k):T[k] for k in T.index if T[k]>=100 and DUL.get(k) in AFR and milli(k) in AVR})
koy('dm-sui',"İsviçre'de doğmuş ama başka bir ülkenin milli takımında oynamış bir futbolcu",UD,{int(k):T[k] for k in T.index if T[k]>=80 and DUL.get(k)=='Switzerland' and milli(k) not in(None,'','Switzerland')})
koy('dg-sur',"Surinam'da doğmuş bir futbolcu",UD,{int(k):T[k] for k in T.index if DUL.get(k)=='Suriname' and T[k]>=80})
koy('dg-0502','5 Şubat doğumlu bir futbolcu',"Hagi, Neymar ve Ronaldo'nun günü",{int(k):T[k] for k in T.index if k in db.index and pd.notna(db[k]) and (db[k].month,db[k].day)==(2,5) and T[k]>=150})
# ---- H) bonservis ----
TR=pd.read_pickle(Y+'trf.pkl');TB="Tüm zamanlar · 2026 yazına kadar";TR=TR[TR.d<'2026-10']
def trf(i,q,kos,no=TB):koy('tr-'+i,q,no,(TR[kos].groupby('p').fee.max()/1e6).to_dict())
for i,c,q,e in [('s-ben',294,"Benfica'nın",30),('s-por',720,"Porto'nun",30),('s-aja',610,"Ajax'ın",25),('s-mon',162,"Monaco'nun",30),('s-bvb',16,"Borussia Dortmund'un",25),('s-lyo',1041,"Lyon'un",25),('s-sou',180,"Southampton'ın",20),('s-spo',336,"Sporting'in",15),('s-val',1049,"Valencia'nın",25)]:trf(i,f'{q} en az {e} milyon € bonservisle sattığı bir futbolcu',(TR.f==c)&(TR.fee>=e*1e6))
for i,c,q,e in [('mil',5,"Milan'ın",30),('int',46,"Inter'in",30),('bvb',16,"Borussia Dortmund'un",25),('new',762,"Newcastle United'ın",30),('tot',148,"Tottenham'ın",40),('nap',6195,"Napoli'nin",30)]:trf(i,f'{q} en az {e} milyon € bonservis ödediği bir futbolcu',(TR.t==c)&(TR.fee>=e*1e6))
PV=pd.read_csv('/home/user/tmdata/player_valuations.csv.gz',usecols=['player_id','market_value_in_eur']).groupby('player_id').market_value_in_eur.max()/1e6
MVX={int(k):max(v,mv.get(k,0)) for k,v in PV.items()}
koy('tr-mv100','Piyasa değeri 100 milyon €\'yu görmüş bir futbolcu',"Transfermarkt · 2026 yazına kadar",{k:v for k,v in MVX.items() if v>=100})
koy('tr-mvtur','Piyasa değeri 15 milyon €\'yu görmüş bir Türk futbolcu',"Transfermarkt · 2026 yazına kadar",{k:v for k,v in MVX.items() if v>=15 and uyruk(k)=='Türkiye'})
SAU=set(pd.read_csv('/home/user/tmdata/clubs.csv.gz').query("domestic_competition_id=='SA1'").club_id);z=TR[(TR.d>='2023-06-01')&(TR.d<='2023-09-30')&TR.t.isin(SAU)&~TR.f.isin(SAU)]
koy('tr-suudi23',"2023 yazında Suudi Arabistan'a transfer olan bir futbolcu","Haziran–Eylül 2023",{int(k):mv.get(k,0) for k in z.p.unique() if mv.get(k,0)>=8})
RAK=[(418,131),(418,13),(5,46),(141,36),(141,114),(36,114),(985,281),(985,31),(11,148),(11,631),(631,148),(27,16),(12,398),(506,46),(506,416),(371,124),(720,294),(294,336),(720,336),(583,244),(610,383),(610,234),(150,368),(29,31),(33,16),(189,209),(506,5)]
rk={frozenset(x) for x in RAK};z=TR[pd.Series([frozenset((a,b)) in rk for a,b in zip(TR.f,TR.t)],index=TR.index).values&~TR.tip.astype(str).str.contains('Loan|loan|Return')]
# ---- G) şampiyonluklar ----
KOD={'mu':985,'lee':399,'bla':164,'ars':11,'che':631,'mci':281,'lei':1003,'liv':31,'bar':131,'rm':418,'atl':13,'dep':897,'val':1049,'sam':1038,'mil':5,'juv':506,'laz':398,'rom':12,'int':46,'nap':6195,'kai':2,'stu':79,'wer':86,'bay':27,'bvb':16,'wol':82,'lev':15,'om':244,'psg':583,'nan':995,'aux':290,'mon':162,'len':826,'bor':40,'lyo':1041,'lil':1082,'mtp':969,'bjk':114,'gs':141,'fb':36,'bur':20,'bas':6890,'ts':449,'aja':610,'por':720}
def ac(y0,s):return {y0+i:KOD[x] for i,x in enumerate(s.split()) if x!='-'}
SAMP={'GB1':ac(1991,'lee mu mu bla mu mu ars mu mu mu ars mu ars che che mu mu mu che mu mci mu mci che lei che mci mci liv mci mci mci mci liv ars'),
 'ES1':ac(1990,'bar bar bar bar rm atl rm bar bar dep rm val rm val bar bar rm rm bar bar bar rm bar atl bar bar rm bar bar rm atl rm bar rm bar bar'),
 'IT1':ac(1990,'sam mil mil mil juv mil juv juv mil laz rom juv juv mil juv int int int int int mil juv juv juv juv juv juv juv juv juv int mil nap int nap int'),
 'L1':ac(1990,'kai stu wer bay bvb bvb bay kai bay bay bay bvb bay wer bay bay stu bay wol bay bvb bvb bay bay bay bay bay bay bay bay bay bay bay lev bay bay'),
 'FR1':ac(1990,'om om - psg nan aux mon len bor mon nan lyo lyo lyo lyo lyo lyo lyo bor om lil mtp psg psg psg psg mon psg psg psg lil psg psg psg psg psg'),
 'TR1':ac(1990,'bjk bjk gs gs bjk fb gs gs gs gs fb gs bjk fb fb gs fb gs bjk bur fb gs gs fb gs bjk bjk gs gs bas bjk ts gs gs gs gs'),
 'CL':ac(1992,'om mil aja juv bvb rm mu rm bay rm mil por liv bar mil mu bar int bar che bay rm bar rm rm rm liv bay che rm mci rm psg psg')}
assert all(max(v)==2025 for v in SAMP.values()),{k:max(v) for k,v in SAMP.items()}
sz=MG.set_index(['competition_id','team_id','y']).sort_index();KDR={};VAR=set(zip(MG.player_id,MG.y));VARC=set(zip(MG.player_id,MG.y,MG.team_id))
ST={};YOL=set()
for f in glob.glob(Y+'st/*.csv')+glob.glob(Y+'ek/*.csv'):
    for x in csv.DictReader(open(f)):
        if x['ct'].isdigit():
            g=lambda t:int(t[:4]) if re.match(r'\d{4}-',t or '') else None;z=ST.setdefault(x['p'].split('/')[-1],{}).setdefault(int(x['ct']),[]);t=(g(x['b']),g(x['e']),int(float(x['m'])) if re.match(r'[\d.]+$',x['m'] or '') else None)
            if t not in z:z.append(t)
def sampkadro(l,y,c):
    r={}
    if (l,c,y) in sz.index:
        d=sz.loc[[(l,c,y)]];r={int(k):int(v) for k,v in zip(d.player_id,d.nb_on_pitch)}
    if 1:
        for q,(m,b,e) in WK.get(c,{}).items():
            k=anahtar(q)
            if not(y<2004 or (l=='CL' and y<2005) or k in EK):continue
            if q in ST:   # ayrı ayrı dönemler (iki kez aynı kulüpte oynayanlar)
                m,b,e=next(((m_,b_,e_) for b_,e_,m_ in ST[q].get(c,()) if b_ and b_<=y and (e_ or b_+1)>y and (m_ is None or m_>=5)),(0,None,None));m=m or (10 if b else 0)
            if k in KD.get(c,{}) and k not in r and m and m>=5 and b and b<=y and (e or b+1)>y and WD[q]['d'] and y-int(WD[q]['d'][:4])>=17:
                if isinstance(k,int) and (k,y) in VAR:   # o sezonu veride var: başka takımdaysa sayma
                    if (k,y,c) not in VARC:continue
                r[k]=10;YOL.add(q)
    return r
SM=collections.defaultdict(lambda:collections.defaultdict(list))
for l,v in SAMP.items():
    for y,c in v.items():
        KDR[l,y]=sampkadro(l,y,c)
        for k in KDR[l,y]:SM[k][l].append(c)
def smp(i,q,no,f):koy('sm-'+i,q,no,{k:sum(len(x) for x in v.values()) for k,v in SM.items() if f(v)})
S90="1990'dan 2026'ya kadar · o sezon en az bir maç oynamış"
smp('pl-es','Hem İngiltere hem İspanya şampiyonu olmuş bir futbolcu',S90,lambda v:v['GB1'] and v['ES1'])
smp('pl-it','Hem İngiltere hem İtalya şampiyonu olmuş bir futbolcu',S90,lambda v:v['GB1'] and v['IT1'])
smp('es-it','Hem İspanya hem İtalya şampiyonu olmuş bir futbolcu',S90,lambda v:v['ES1'] and v['IT1'])
smp('pl-de','Hem İngiltere hem Almanya şampiyonu olmuş bir futbolcu',S90,lambda v:v['GB1'] and v['L1'])
smp('es-de','Hem İspanya hem Almanya şampiyonu olmuş bir futbolcu',S90,lambda v:v['ES1'] and v['L1'])
smp('3lig',"Avrupa'nın 5 büyük liginin en az 3'ünde şampiyon olmuş bir futbolcu",S90,lambda v:sum(bool(v[l]) for l in B5)>=3)
smp('pl2',"Premier Lig'i iki farklı kulüple kazanmış bir futbolcu",S90.replace("1990'dan","1992'den"),lambda v:len(set(v['GB1'])-{399})>=2)
smp('tr2',"Süper Lig'i en az iki farklı kulüple kazanmış bir futbolcu",S90,lambda v:len(set(v['TR1']))>=2)
smp('tr-b5',"Hem Süper Lig'de hem Avrupa'nın 5 büyük liginden birinde şampiyon olmuş bir futbolcu",S90,lambda v:v['TR1'] and any(v[l] for l in B5))
smp('cl3',"Şampiyonlar Ligi'ni en az 3 kez kazanmış bir futbolcu","1993'ten 2026'ya kadar · o sezon turnuvada en az bir maç oynamış",lambda v:len(v['CL'])>=3)
smp('it2',"Serie A'yı en az iki farklı kulüple kazanmış bir futbolcu",S90,lambda v:len(set(v['IT1']))>=2)
smp('es2',"La Liga'yı en az iki farklı kulüple kazanmış bir futbolcu",S90,lambda v:len(set(v['ES1']))>=2)
json.dump(sorted(YOL-set(ST)),open(Y+'yeni_st.json','w'))
pickle.dump({'SM':{k:dict(v) for k,v in SM.items()},'KDR':KDR},open(Y+'samp.pkl','wb'))

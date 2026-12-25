# Çeşit turu: hocaların futbolcuları, kulüp golcüleri, derbiler, kadrolar, transferler → cesit/kume.json
#   python3 tools/cesit/kume.py      (veri klasörleri: tumzaman, binlik, cesit; bkz. cek.py)
import os,sys
C_='/home/user/cesit/';H_=os.path.dirname(os.path.abspath(__file__))+'/';BN=H_+'../binlik/'
__file__=BN+'kume.py'
exec(open(BN+'kume.py').read().split("if '-b' in sys.argv")[0])
b_=open(BN+'kume_b.py').read()
exec(b_.split('# ---- L)')[0])                       # MG: sezon × kulüp × lig, iki kaynağın büyüğü
EK=pickle.load(open(Y+'eksik.pkl','rb'))['E']
exec(b_[b_.index("ST={};YOL=set()"):b_.index("def sampkadro")])
TZ="Tüm zamanlar, 2025–26 sonuna kadar"
VAR=set(zip(MG.player_id,MG.y));VARC=set(zip(MG.player_id,MG.y,MG.team_id));KY=MG.groupby(['team_id','y','player_id']).nb_on_pitch.sum()
def kadroY(c,y,e=1):   # c kulübünde y sezonunda oynayanlar
    r={}
    if (c,y) in KY.index:r={int(k):int(v) for k,v in KY.loc[(c,y)].items() if v>=e}
    for q,(m,b,s) in WK.get(c,{}).items():
        k=anahtar(q)
        if not(y<2005 or k in EK) or k in r or k not in KD.get(c,{}):continue
        if q in ST:m,b,s=next(((m_,b1,e1) for b1,e1,m_ in ST[q].get(c,()) if b1 and b1<=y and (e1 or b1+1)>y and (m_ is None or m_>=5)),(0,None,None));m=m or (10 if b else 0)
        if m and m>=5 and b and b<=y and (s or b+1)>y and WD[q]['d'] and y-int(WD[q]['d'][:4])>=17:
            if isinstance(k,int) and (k,y) in VAR and (k,y,c) not in VARC:continue
            r[k]=8
    return r
# ---- hocaların futbolcuları ----
HM=pd.read_pickle(Y+'hoca_mac.pkl');HM['d']=HM.d.astype(str)
GG=pd.read_csv('/home/user/tmdata/games.csv.gz',usecols=['game_id','home_club_id','away_club_id','home_club_manager_name','away_club_manager_name'])
GH=pd.concat([GG[['game_id','home_club_id','home_club_manager_name']].set_axis(['game_id','player_club_id','h'],axis=1),GG[['game_id','away_club_id','away_club_manager_name']].set_axis(['game_id','player_club_id','h'],axis=1)])
DH=DA.merge(GH,on=['game_id','player_club_id'])
def hoca(i,q,no,ad=None,kul=None,eski={},e=3):
    r=collections.Counter()
    if ad:
        z=DH[DH.h==ad]
        if kul:z=z[z.player_club_id.isin(kul)]
        for k,v in z.groupby('player_id').size().items():r[int(k)]+=int(v)
    for c,ys in eski.items():
        for y in ys:
            for k,v in kadroY(c,y,e).items():r[k]+=v
    koy('hf-'+i,q+' çalıştırdığı bir futbolcu',no,{k:v for k,v in r.items() if v>=e})
R_=lambda a,b:range(a,b+1)
KT='Kulüp takımlarında, 2025–26 sonuna kadar'
hoca('guardiola',"Pep Guardiola'nın",'Barcelona, Bayern Münih ya da Manchester City','Pep Guardiola',None,{131:R_(2008,2011)})
hoca('mourinho',"José Mourinho'nun",KT,'José Mourinho',None,{720:[2002,2003],631:R_(2004,2006),46:[2008,2009],418:[2010,2011]})
hoca('klopp',"Jürgen Klopp'un",'Mainz, Borussia Dortmund ya da Liverpool','Jürgen Klopp',None,{39:R_(2001,2007),16:R_(2008,2011)})
hoca('ancelotti',"Carlo Ancelotti'nin",KT,'Carlo Ancelotti',[27,29,418,583,6195],{130:[1996,1997],506:[1999,2000],5:R_(2002,2008),631:[2009,2010]})
hoca('ferguson',"Alex Ferguson'un Manchester United'da",'1986–2013','Sir Alex Ferguson',None,{985:R_(1987,2011)})
hoca('wenger',"Arsène Wenger'in Arsenal'de",'1996–2018','Arsène Wenger',[11],{11:R_(1997,2011)})
hoca('terim',"Fatih Terim'in Galatasaray'da",'Bütün dönemleri sayılır','Fatih Terim',[141],{141:[1996,1997,1998,1999,2002,2003,2011]})
hoca('simeone',"Diego Simeone'nin Atlético Madrid'de","2011'den 2025–26 sonuna kadar",'Diego Simeone',[13])
hoca('zidane',"Zinédine Zidane'ın Real Madrid'de",'2016–2018 ve 2019–2021','Zinédine Zidane',[418])
hoca('conte',"Antonio Conte'nin",KT,'Antonio Conte',[46,148,506,631,6195],{506:[2011],1390:[],332:[2008]})
hoca('gunes',"Şenol Güneş'in Beşiktaş'ta",'2015–2019 ve 2022–2023','Şenol Güneş',[114])
hoca('buruk',"Okan Buruk'un Galatasaray'da","2022'den 2025–26 sonuna kadar",'Okan Buruk',[141])
hoca('lenrique',"Luis Enrique'nin Barcelona'da ya da PSG'de","2025–26 sonuna kadar",'Luis Enrique',[131,583])
hoca('allegri',"Massimiliano Allegri'nin Juventus'ta",'2014–2019 ve 2021–2024','Massimiliano Allegri',[506])
hoca('rijkaard',"Frank Rijkaard'ın Barcelona'da",'2003–2008',None,None,{131:R_(2003,2007)})
hoca('cruyff',"Johan Cruyff'un Barcelona'da",'Hoca olarak, 1988–1996',None,None,{131:R_(1988,1995)})
hoca('kocaman',"Aykut Kocaman'ın Fenerbahçe'de",'2010–2013 ve 2017–2018','Aykut Kocaman',[36],{36:[2010,2011]})
hoca('pochettino',"Mauricio Pochettino'nun Tottenham'da",'2014–2019','Mauricio Pochettino',[148])
hoca('lucescu',"Mircea Lucescu'nun Galatasaray'da ya da Beşiktaş'ta",'2000–2004',None,None,{141:[2000,2001],114:[2002,2003]})
hoca('delbosque',"Vicente del Bosque'nin Real Madrid'de",'1999–2003',None,None,{418:[2000,2001,2002]})
# ---- kulüp golcüleri (lig) ----
LIG={131:'ES1',418:'ES1',13:'ES1',985:'GB1',31:'GB1',11:'GB1',631:'GB1',281:'GB1',148:'GB1',5:'IT1',46:'IT1',506:'IT1',12:'IT1',6195:'IT1',27:'L1',16:'L1',583:'FR1',141:'TR1',114:'TR1',449:'TR1'}
GOL={}
for c,l in LIG.items():
    w=collections.defaultdict(dict)
    for x in csv.DictReader(open(C_+f'gol/{c}.csv')):
        q=x['p'].split('/')[-1];w[q][x['x']]=max(w[q].get(x['x'],0),float(x['g']));WD.setdefault(q,{'tm':int(x['tm']) if x['tm'].isdigit() else None,'sl':int(x['sl']),'d':x['d'][:10],'uy':set()})
        if x['tm'].isdigit():TMQ.setdefault(int(x['tm']),q)
        AY.setdefault(q,{'tr':x['tr'],'en':x['en'],'trw':'','enw':'','mevki':'','spor':'','milli':''})
    r={anahtar(q):sum(v.values()) for q,v in w.items()};d=MG[(MG.team_id==c)&(MG.competition_id==l)].groupby('player_id').goals.sum()
    dg=lambda k:str(DP.date_of_birth.get(k) or '')[:4] if isinstance(k,int) else ''
    GOL[c]={k:(r.get(k,0) if not(isinstance(k,int) and d.get(k,0) and dg(k)>='1986') else 0,int(d.get(k,0)) if isinstance(k,int) else 0) for k in set(r)|{int(k) for k,v in d.items() if v>=8}}   # yeni kuşakta sezon verisi, eskilerde Vikiveri
AD_={131:"Barcelona",418:"Real Madrid",13:"Atlético Madrid",985:"Manchester United",31:"Liverpool",11:"Arsenal",631:"Chelsea",281:"Manchester City",148:"Tottenham",5:"Milan",46:"Inter",506:"Juventus",12:"Roma",6195:"Napoli",27:"Bayern Münih",16:"Borussia Dortmund",583:"PSG",141:"Galatasaray",114:"Beşiktaş",449:"Trabzonspor"}
for c,e in {131:50,418:50,13:40,985:50,31:50,11:50,631:40,281:40,148:50,5:40,46:40,506:40,12:40,6195:35,27:50,16:40,583:30,141:35,114:35}.items():
    koy(f'kg-{c}',f"{AD_[c]} formasıyla ligde en az {e} gol atmış bir futbolcu",TZ,{k:max(v) for k,v in GOL[c].items() if max(v)>=e})
# ---- kadrolar ----
KS=" kadrosundan bir futbolcu"
for i,c,y,q,no in [('bar06',131,2005,"2006 Şampiyonlar Ligi'ni kazanan Barcelona'nın",''),('rm02',418,2001,"Zidane'ın volesiyle Şampiyonlar Ligi'ni kazanan Real Madrid'in (2002)",''),('bay01',27,2000,"2001 Şampiyonlar Ligi'ni kazanan Bayern Münih'in",''),('bvb97',16,1996,"1997 Şampiyonlar Ligi'ni kazanan Borussia Dortmund'un",''),
 ('ars06',11,2005,"2006'da Şampiyonlar Ligi finali oynayan Arsenal'in",''),('lev02',15,2001,"2002'de üç kupayı da son anda kaçıran Leverkusen'in",''),('bvb11',16,2010,"2010–11 Bundesliga şampiyonu Dortmund'un",''),('val04',1049,2003,"2004'te La Liga'yı ve UEFA Kupası'nı kazanan Valencia'nın",''),('liv14',31,2013,"2013–14'te şampiyonluğu son haftalarda kaçıran Liverpool'un",''),
 ('vil06',1050,2005,"2006'da Şampiyonlar Ligi yarı finali oynayan Villarreal'in",''),('rom18',12,2017,"2018'de Barcelona'yı eleyip Şampiyonlar Ligi yarı finali oynayan Roma'nın",''),('juv12',506,2011,"2011–12'de Serie A'yı yenilgisiz kazanan Juventus'un",''),('sge22',24,2021,"2022 Avrupa Ligi'ni kazanan Eintracht Frankfurt'un",''),
 ('fb13',36,2012,"2013'te Avrupa Ligi yarı finali oynayan Fenerbahçe'nin",''),('fb07',36,2006,"100. yılında şampiyon olan Fenerbahçe'nin (2006–07)",''),('bjk09',114,2008,"2008–09'da ligi ve kupayı kazanan Beşiktaş'ın",''),('gs23',141,2022,"2022–23 Süper Lig şampiyonu Galatasaray'ın",''),('gs25',141,2024,"2024–25 Süper Lig şampiyonu Galatasaray'ın",''),('bjk17',114,2016,"2016–17 Süper Lig şampiyonu Beşiktaş'ın",''),
 ('gs06',141,2005,"2005–06'da son hafta şampiyon olan Galatasaray'ın",''),('gs02',141,2001,"2001–02 Süper Lig şampiyonu Galatasaray'ın",''),('ts11',449,2010,"2010–11'de 82 puanla ikinci olan Trabzonspor'un",''),('int98',46,1997,"1998 UEFA Kupası'nı kazanan Inter'in",'')]:
    koy('kd-'+i,q+KS,no or 'O sezon en az bir resmi maça çıkmış',kadroY(c,y))
# ---- transferler ----
TR=pd.read_pickle(Y+'trf.pkl');TR=TR[(TR.d<'2026-10')&~TR.tip.astype(str).str.contains('Return')];TB="Tüm zamanlar, 2026 yazına kadar"
def trf(i,q,kos):koy('tr-'+i,q,TB,(TR[kos].groupby('p').fee.max()/1e6).to_dict())
for i,c,q,e in [('s-rm',418,"Real Madrid'in",30),('s-bar',131,"Barcelona'nın",30),('s-che',631,"Chelsea'nin",35),('s-liv',31,"Liverpool'un",30),('s-juv',506,"Juventus'un",30),('s-rom',12,"Roma'nın",25),('s-lyo',1041,"Lyon'un",25),('s-sev',368,"Sevilla'nın",20),('s-sou',180,"Southampton'ın",25),('s-lev',15,"Bayer Leverkusen'in",25),('s-ata',800,"Atalanta'nın",25),('s-lil',1082,"Lille'in",25),('s-rbs',409,"Red Bull Salzburg'un",15),('s-gs',141,"Galatasaray'ın",7),('s-bjk',114,"Beşiktaş'ın",6),('s-ts',449,"Trabzonspor'un",5),('s-mu',985,"Manchester United'ın",25)]:
    trf(i,f'{q} en az {e} milyon euroya sattığı bir futbolcu',(TR.f==c)&(TR.fee>=e*1e6))
for i,c,q,e in [('bvb',16,"Borussia Dortmund'un",25),('rom',12,"Roma'nın",25),('avl',405,"Aston Villa'nın",30),('whu',379,"West Ham United'ın",30),('eve',29,"Everton'ın",25),('rbl',23826,"RB Leipzig'in",20),('ts',449,"Trabzonspor'un",4),('lei',1003,"Leicester City'nin",20)]:
    trf(i,f'{q} en az {e} milyon euroya aldığı bir futbolcu',(TR.t==c)&(TR.fee>=e*1e6))
LO=TR[TR.tip=='Loan']
for i,c,q in [('gs',141,"Galatasaray'da"),('fb',36,"Fenerbahçe'de"),('bjk',114,"Beşiktaş'ta"),('ts',449,"Trabzonspor'da"),('rm',418,"Real Madrid'de"),('bar',131,"Barcelona'da"),('che',631,"Chelsea'de"),('mu',985,"Manchester United'da")]:
    koy('kr-'+i,f'{q} kiralık oynamış bir futbolcu',TB,{int(p):KD[c][int(p)] for p in LO[LO.t==c].p.unique() if int(p) in KD[c]})
# bonservissiz: gerçek bedava imza ile bilinmeyen bonservis veride ayrılmıyor; değeri yüksek adaylar elle seçiliyor
z=TR[(TR.fee.fillna(-1)==0)&(TR.tip!='Loan')&(TR.d>='1995-12')]
for c in(418,131,506,46,5,27,583,985,631,31,141,36,114,11,281):
    d={int(p):v/1e6 for p,v in z[z.t==c].groupby('p').mv.max().items() if v>=6e6};print('BEDAVA',c,', '.join(f'{ad0(k)} {v:.0f}' for k,v in sorted(d.items(),key=lambda t:-t[1])))
json.dump({'S':S,'SORU':SORU,'WD':{q:[v['tm'],v['sl'],v['d']] for q,v in WD.items()}},open(C_+'kume.json','w'),ensure_ascii=False)
pickle.dump(dict(AY),open(C_+'ay.pkl','wb'));tm={int(k) for d in S.values() for k in d if k.isdigit()}
json.dump({str(k):{'ad':ad0(k),'u':uyruk(k),'d':str(DP.date_of_birth.get(k) or (pr.date_of_birth.get(k) if k in pr.index else '') or '')[:10],'mv':round(mv.get(k,0),1)} for k in tm if isinstance(ad0(k),str)},open(C_+'kisi.json','w'),ensure_ascii=False)
print(len(S),'soru',{i:len(d) for i,d in S.items()})
AD0=lambda k:ad0(int(k)) if k.isdigit() else (AY.get(k,{}).get('tr') or AY.get(k,{}).get('en') or k)
with open(C_+'bak.txt','w') as f:
    for i,d in S.items():f.write(f"## {i} | {SORU[i][0]} | {len(d)}\n"+', '.join(f'{AD0(k)} {v:.0f}' for k,v in sorted(d.items(),key=lambda t:-t[1]))+'\n')

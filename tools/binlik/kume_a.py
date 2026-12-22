# kume.py birinci yarı (exec ile çalışır): kulüp çiftleri, çok kulüplüler, takım arkadaşları, ligde uyruk
# ---- A) hem X hem Y ----
KUL={29:'Everton',762:'Newcastle',405:'Aston Villa',379:'West Ham',610:'Ajax',383:'PSV',720:'Porto',294:'Benfica',336:'Sporting',162:'Monaco',244:'Marsilya',430:'Fiorentina',130:'Parma',1050:'Villarreal',33:'Schalke',371:'Celtic',416:'Torino',79:'Stuttgart',985:'Manchester United',281:'Manchester City',31:'Liverpool',631:'Chelsea',11:'Arsenal',418:'Real Madrid',131:'Barcelona',13:'Atlético Madrid',1049:'Valencia',5:'Milan',12:'Roma',506:'Juventus',27:'Bayern Münih',583:'PSG',141:'Galatasaray',36:'Fenerbahçe',114:'Beşiktaş',1041:'Lyon',189:'Boca Juniors',209:'River Plate',683:'Olympiakos',800:'Atalanta',46:'Inter',86:'Werder Bremen',681:'Real Sociedad'}
for a,b in [(610,131),(610,985),(610,5),(430,506),(430,12),(405,631),(405,31),(244,631),(244,11),(244,583),(162,131),(162,418),(162,985),(383,131),(379,31),(379,11),(29,985),(294,418),(294,583),(418,1049),(720,631),(720,418),(762,31),(79,27),(33,27),(631,583),(371,31),(130,506),(1050,13),(416,506),(281,418),(336,985),(36,244),(141,244),(114,294),(141,610)]:
    koy(f'eu-kk-{a}-{b}',f'Hem {KUL[a]} hem {KUL[b]} formasıyla resmi maça çıkmış bir futbolcu',TZ,{k:min(KD[a][k],KD[b][k]) for k in KD[a] if k in KD[b]})
def cok(ks,e):
    c=collections.defaultdict(list)
    for x in ks:
        for k,v in KD[x].items():c[k].append(v)
    return {k:sorted(v)[-e] for k,v in c.items() if len(v)>=e}
koy('ck-ita3',"Juventus, Milan ve Inter'in üçünde de forma giymiş bir futbolcu",TZ,cok([506,5,46],3))
koy('ck-big6',"Premier Lig'in altı büyüğünden en az 3'ünde forma giymiş bir futbolcu",'Manchester United, Manchester City, Liverpool, Arsenal, Chelsea, Tottenham',cok([985,281,31,631,11,148],3))
koy('ck-dort',"Galatasaray, Fenerbahçe, Beşiktaş ve Trabzonspor'un en az 3'ünde forma giymiş bir futbolcu",TZ,cok([141,36,114,449],3))
koy('ck-dev4',"Avrupa'nın 12 devinden en az 4'ünde forma giymiş bir futbolcu",'Real Madrid, Barcelona, Bayern, Juventus, Milan, Inter, PSG, Man United, Man City, Liverpool, Chelsea, Arsenal',cok([418,131,27,506,5,46,985,31,631,11,281,583],4))
TRL=collections.Counter()
for k,v in P[(P.competition_id=='TR1')&(P.nb_on_pitch>0)].groupby('player_id').nb_on_pitch.sum().items():TRL[int(k)]+=int(v)
for k,v in DA[DA.competition_id=='TR1'].groupby('player_id').size().items():TRL[int(k)]=max(TRL[int(k)],int(v))
for c in(141,36,114,449,20):
    for k,v in KD[c].items():TRL[k]=max(TRL[k],v)
for i,c,q in [('bar',131,"Barcelona'da forma giymiş, Türkiye'de de oynamış bir futbolcu"),('mil',5,"Milan'da forma giymiş, Türkiye'de de oynamış bir futbolcu"),('int',46,"Inter'de forma giymiş, Türkiye'de de oynamış bir futbolcu"),('ars',11,"Arsenal'de forma giymiş, Türkiye'de de oynamış bir futbolcu"),('psg',583,"PSG'de forma giymiş, Türkiye'de de oynamış bir futbolcu"),('bay',27,"Bayern Münih'te forma giymiş, Türkiye'de de oynamış bir futbolcu"),('liv',31,"Liverpool'da forma giymiş, Türkiye'de de oynamış bir futbolcu"),('che',631,"Chelsea'de forma giymiş, Türkiye'de de oynamış bir futbolcu")]:
    koy('ct-'+i,q,TZ+' · resmi maç',{k:min(v,TRL[k]) for k,v in KD[c].items() if TRL.get(k)})
# ---- B) takım arkadaşları ----
SZ=P[P.nb_on_pitch>0].groupby(['team_id','y','player_id']).nb_on_pitch.sum()
DONEM={(8198,985):(2003,2009),(3207,11):(1999,2007),(3924,631):(2004,2012),(3373,131):(2003,2008)}   # Wikidata iki ayrı dönemi tek dönem gibi birleştiriyor; sonrakiler maç verisinden gelir
def arkadas(pid,c,e=10,takvim=False):
    r=collections.Counter();kl=str(pr.position.get(pid)).startswith('Goal');kaleci=lambda k:str(pr.position.get(k)).startswith('Goal')
    s=SZ.loc[c] if c in SZ.index.get_level_values(0) else pd.Series(dtype=float);me=s.xs(pid,level='player_id') if len(s) and pid in s.index.get_level_values(1) else pd.Series(dtype=float)
    Ys={int(y):int(v) for y,v in me.items() if v>=e}
    for y,v in Ys.items():
        if y>=2012 and not takvim:continue
        for k,u in s.loc[y].items():
            if k!=pid and min(u,v)>=e and not(kl and kaleci(k)):r[int(k)]+=min(u,v)
    g=DA[(DA.player_id==pid)&(DA.player_club_id==c)].game_id
    if len(g):
        for k,v in DA[DA.game_id.isin(g)&(DA.player_club_id==c)&(DA.player_id!=pid)].groupby('player_id').size().items():
            if v>=e:r[int(k)]+=int(v)
    q=TMQ.get(pid);b0,e0=DONEM.get((pid,c)) or ((WK[c].get(q) or (0,None,None))[1:] if c in WK else (None,None))
    if b0:
        for q2,(mm,b,s2) in WK[c].items():
            k=anahtar(q2)
            if (b0<2004 or (isinstance(k,int) and k not in SIL)) and k!=pid and k in KD[c] and k not in r and mm and mm>=20 and b and WD[q2]['d'] and min(s2 or b+1,e0 or 2012,2012)-max(b,b0,int(WD[q2]['d'][:4])+18)>=1 and not(kl and 'goalkeeper' in AY.get(q2,{}).get('mevki','')):r[k]=20
    return r
T10='ikisi de aynı sezon en az 10 maç oynamış';B10='en az 10 maç birlikte'
for pid,c,q,no in [(8198,985,"Cristiano Ronaldo'nun Manchester United'da",T10),(3373,131,"Ronaldinho'nun Barcelona'da",T10),(3111,418,"Zinédine Zidane'ın Real Madrid'de",T10),(3207,11,"Thierry Henry'nin Arsenal'de",T10),(3924,631,"Didier Drogba'nın Chelsea'de",T10),(3366,5,"Kaká'nın Milan'da",T10),(3109,31,"Steven Gerrard'ın Liverpool'da",T10),(3140,46,"Ronaldo Nazário'nun Inter'de",T10),(197838,1003,"Jamie Vardy'nin Leicester City'de",B10),(28003,69261,"Lionel Messi'nin Inter Miami'de",B10),(8198,18544,"Cristiano Ronaldo'nun Al-Nassr'da",B10),(21369,13,"Arda Turan'ın Atlético Madrid'de",T10),(126414,46,"Hakan Çalhanoğlu'nun Inter'de",B10),(861410,418,"Arda Güler'in Real Madrid'de",B10),(845654,506,"Kenan Yıldız'ın Juventus'ta",B10),(35664,11,"Mesut Özil'in Arsenal'de",B10),(3703,164,"Tugay Kerimoğlu'nun Blackburn Rovers'ta",T10),(6569,681,"Nihat Kahveci'nin Real Sociedad'da",T10)]:
    koy(f'ta-{pid}-{c}',f'{q} birlikte sahaya çıktığı bir takım arkadaşı',no,arkadas(pid,c,takvim=c in(69261,18544)))
# ---- F) ligde uyruk ----
sa=pd.read_csv(D+'team_competitions_seasons.csv',low_memory=False);LU=set(zip(sa.competition_id,sa.club_id,sa.season_id))
ULKE={'bra':('Brazil','Brezilyalı'),'net':('Netherlands','Hollandalı'),'por':('Portugal','Portekizli'),'ger':('Germany','Alman'),'ita':('Italy','İtalyan'),'arg':('Argentina','Arjantinli'),'den':('Denmark','Danimarkalı'),'cro':('Croatia','Hırvat'),'nig':('Nigeria','Nijeryalı'),'cot':("Cote d'Ivoire",'Fildişi Sahilli'),'sen':('Senegal','Senegalli'),'fra':('France','Fransız'),'eng':('England','İngiliz'),'kor':('Korea, South','Güney Koreli')}
LAD={'GB1':"Premier Lig'de",'ES1':"La Liga'da",'IT1':"Serie A'da",'L1':"Bundesliga'da",'TR1':"Süper Lig'de"}
for f in sorted(glob.glob(Y+'sgl/lu-*.csv')):
    i=os.path.basename(f)[:-4];_,lig,u=i.split('-');ul=ULKE[u][0];r=collections.Counter()
    for k,v in P[(P.competition_id==lig)&(P.nb_on_pitch>0)].groupby('player_id').nb_on_pitch.sum().items():
        if spor_ok(int(k),ul) and (uyruk(int(k))==ul or MILLI.get(TMQ.get(int(k)))):r[int(k)]=int(v)
    for k,v in DA[DA.competition_id==lig].groupby('player_id').size().items():
        if uyruk(int(k))==ul and spor_ok(int(k),ul):r[int(k)]=max(r[int(k)],int(v))
    for x in csv.DictReader(open(f)):
        q=x['p'].split('/')[-1];k=int(x['tm']) if x['tm'].isdigit() else q;dg=x['d'][:4] if x['d'][:4].isdigit() else ''
        if isinstance(k,str) and dg>'1980':continue
        g=lambda s:int(s[:4]) if re.match(r'\d{4}-',s or '') else None
        WD.setdefault(q,{'tm':k if isinstance(k,int) else None,'sl':int(x['sl']),'d':x['d'][:10] if dg else '','uy':set()});TMQ.setdefault(k,q)
        if not spor_ok(k,ul) or (isinstance(k,int) and uyruk(k) not in(None,ul) and not MILLI.get(q)):continue
        b,e=g(x['s']),g(x['e']);mm=int(float(x['m'])) if re.match(r'[\d.]+$',x['m'] or '') else None
        if b is None or k in r or (int(x['ct']),k) in SUP:continue
        if not any((lig,int(x['ct']),y) in LU for y in range(b,max(e or b+1,b+1))):continue
        if mm or (mm is None and int(x['sl'])>=8 and not(isinstance(k,int) and k in SIL and SIL[k]<=b and b>=1996)):r[k]=mm or 5
    koy(i,f'{LAD[lig]} forma giymiş bir {ULKE[u][1]} futbolcu',"1992'den 2026'ya kadar" if lig=='GB1' else "1963'ten 2026'ya kadar" if lig=='L1' else TZ,r)

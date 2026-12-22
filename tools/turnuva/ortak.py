V=__import__('sys').argv[1]
import csv,re,unicodedata,collections,glob,os
def n(s):
    s=re.sub(r"(?<=\w)['’`](?=\w)",'',s or '').translate(str.maketrans({'ı':'i','İ':'i','ø':'o','Ø':'o','ł':'l','Ł':'l','đ':'d','Đ':'d','ð':'d','þ':'th','æ':'ae','ß':'ss','ə':'a'})).lower()
    return ' '.join(re.sub(r'[^a-z0-9]+',' ',''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))).split())
K={}   # qid -> kişi
TK=collections.defaultdict(set)  # turnuva -> qid
for f in glob.glob(''+V+'/wd/*.csv'):
    t=os.path.basename(f)[:-4]
    for x in csv.DictReader(open(f)):
        q=x['p'].split('/')[-1];K[q]={'q':q,'tr':x['tr'] or x['en'],'en':x['en'] or x['tr'],'sl':int(x['sl']),'d':x['dogum'][:10],'trw':x['trw'],'enw':x['enw'],'m':x['mevki'],'t':x['takim']};TK[t].add(q)
R=list(csv.DictReader(open(V+'/results.csv')))
RT={(r['date'],r['home_team'],r['away_team']):r for r in R if r['tournament'] in('FIFA World Cup','UEFA Euro')}
def key(r): return ('w' if r['tournament']=='FIFA World Cup' else 'e')+({'2021':'2020'}.get(r['date'][:4],r['date'][:4]) if r['tournament']=='UEFA Euro' else r['date'][:4])
G=[]
for g in csv.DictReader(open(V+'/goalscorers.csv')):
    r=RT.get((g['date'],g['home_team'],g['away_team']))
    if r: G.append({'t':key(r),'date':g['date'],'team':g['team'],'opp':g['away_team'] if g['team']==g['home_team'] else g['home_team'],'ad':g['scorer'],'og':g['own_goal']=='TRUE','pen':g['penalty']=='TRUE','dk':g['minute']})
NAD=collections.defaultdict(set)
for q,k in K.items():
    for a in{n(k['tr']),n(k['en']),n(re.sub(r'\(.*','',k['trw'])),n(re.sub(r'\(.*','',k['enw']))}:
        if a: NAD[a].add(q)
TEAM={'United States':'United States','South Korea':'South Korea','Republic of Ireland':'Ireland','Turkey':'Turk','Türkiye':'Turk','Czech Republic':'Czech','Ivory Coast':'Ivory','DR Congo':'Congo','North Macedonia':'Macedonia'}
def uy(q,team):
    if team=='Yugoslavia' and re.search('Yugoslavia',K[q]['t']):return True
    return TEAM.get(team,team).lower() in K[q]['t'].lower() or (team=='Russia' and 'Soviet' in K[q]['t']) or (team=='Germany' and 'German' in K[q]['t'])
MEMO={}
def esle(ad,t,team):
    k=(ad,t,team)
    if k in MEMO:return MEMO[k]
    a=n(ad);c=NAD.get(a,set());r=None
    for havuz in(c&TK[t],{q for q in c if uy(q,team)},c):
        if len(havuz)==1:r=next(iter(havuz));break
        if len(havuz)>1:
            h2={q for q in havuz if uy(q,team)}
            if len(h2)==1:r=next(iter(h2));break
    if not r:
        ts=set(a.split());son=a.split()[-1]
        for havuz in(TK[t],{q for x in TK for q in TK[x] if x[0] in'we' and abs(int(x[1:])-int(t[1:]))<=8}):
            h=[q for q in havuz if uy(q,team) and any(ts<=set(n(K[q][f]).split()) or (set(n(K[q][f]).split())<=ts and n(K[q][f])) for f in('tr','en'))]
            if len(h)!=1:h=[q for q in havuz if uy(q,team) and any(n(K[q][f]).split()[-1:]==[son] and n(K[q][f])[:1]==a[:1] for f in('tr','en'))]
            if len(h)==1:r=h[0];break
    MEMO[k]=r;return r
for g in G:g['q']=esle(g['ad'],g['t'],g['team'] if not g['og'] else g['opp'])

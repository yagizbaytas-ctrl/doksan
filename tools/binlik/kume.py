# 1000 soru turu: veriden çıkan yeni soruların cevap kümeleri → binlik/kume.json
#   python3 tools/binlik/kume.py      (veri klasörleri: tumzaman ve binlik; bkz. README)
import sys,os;sys.dont_write_bytecode=True;H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,'/home/user/binlik')
from temel2 import *
import pickle
SUP=pickle.load(open(Y+'supheli.pkl','rb'))   # yalnızca Wikidata'nın iddia ettiği, transfer kaydıyla çelişen üyelikler
KD={c:{k:v for k,v in kadro(c).items() if (c,k) not in SUP} for c in WK}
S={};SORU={}
TZ="Tüm zamanlar · 2026'ya kadar"
def koy(i,q,no,d,mn=3):
    d={str(k):float(v) for k,v in d.items()}
    if len(d)<mn:print('AZ',i,len(d));return
    S[i]=d;SORU[i]=[q,no]
db=pd.to_datetime(pr.date_of_birth,errors='coerce')
# ---- milli takım / uyruk ----
WAD={"Cote d'Ivoire":'Ivory Coast','Türkiye':'Turkey','Korea, South':'South Korea','Bosnia-Herzegovina':'Bosnia and Herzegovina'}
MILLI={}
for f in glob.glob(D+'mt*/*.csv')+glob.glob(Y+'mt/*.csv'):
    for x in csv.DictReader(open(f)):
        u=re.sub(r"\s*(men's )?national.*",'',x['tl'])
        if u not in('Galicia','Catalonia','Basque Country','Guadeloupe','Martinique','Yugoslavia','Serbia and Montenegro','Czechoslovakia','Soviet Union','Turkey A2'):
            u={'West Germany':'Germany','East Germany':'Germany'}.get(u,u);d=MILLI.setdefault(x['p'].split('/')[-1],{});d[u]=max(d.get(u,0),int(float(x['m'])) if re.match(r'[\d.]+$',x['m'] or '') else 0)
MILLI={q:{u for u,m in d.items() if m==max(d.values()) or not m} for q,d in MILLI.items()}
AY={}
for f in glob.glob(D+'ay/*.csv')+glob.glob(Y+'ay/*.csv'):
    for x in csv.DictReader(open(f)):AY[x['p'].split('/')[-1]]=x
def spor_ok(k,ulke):
    q=k if isinstance(k,str) else TMQ.get(k);u=WAD.get(ulke,ulke)
    if MILLI.get(q):return u in MILLI[q]
    sp=AY.get(q,{}).get('spor','');return not sp or u in sp
ARA=Y+'ara.pkl'
DA['y']=DA.game_id.map(pd.read_csv('/home/user/tmdata/games.csv.gz',usecols=['game_id','season']).set_index('game_id').season).fillna(DA.date.str[:4].astype(int)-(DA.date.str[5:7]<'07').astype(int)).astype(int)   # 2020 temmuzu hâlâ 2019–20
if '-b' in sys.argv:   # birinci yarıyı önbellekten al
    o=pickle.load(open(ARA,'rb'));S.update(o['S']);SORU.update(o['SORU']);WD.update(o['WD']);TMQ.update(o['TMQ'])
else:
    exec(open(H+'kume_a.py').read());pickle.dump({'S':S,'SORU':SORU,'WD':dict(WD),'TMQ':dict(TMQ)},open(ARA,'wb'))
for b_ in ('b','c'):exec(open(H+f'kume_{b_}.py').read())
json.dump({'S':S,'SORU':SORU,'WD':{q:[v['tm'],v['sl'],v['d']] for q,v in WD.items()}},open(Y+'kume.json','w'),ensure_ascii=False)
tm={int(k) for d in S.values() for k in d if k.isdigit()};qs={(TMQ.get(int(k)) if k.isdigit() else k) for d in S.values() for k in d}-{None}
json.dump(sorted(qs-set(AY)),open(Y+'yeni_ay.json','w'));json.dump(sorted(qs-set(MILLI)-{x['p'].split('/')[-1] for f in glob.glob(Y+'mt/*.csv') for x in csv.DictReader(open(f))}),open(Y+'yeni_mt.json','w'));json.dump(sorted(tm-set(TMQ)),open(Y+'eksiktm.json','w'))
t_=tm|set(DP.index);json.dump({str(k):{'ad':ad0(k),'u':uyruk(k),'d':str(DP.date_of_birth.get(k) or (pr.date_of_birth.get(k) if k in pr.index else '') or '')[:10],'mv':round(mv.get(k,0),1)} for k in t_ if isinstance(ad0(k),str)},open(Y+'kisi.json','w'),ensure_ascii=False)
print(len(S),'soru','· TM kişi',len(tm),'WD eşi yok',len(tm-set(TMQ)),'· ayrıntısı yok',len(qs-set(AY)));print(' '.join(f'{i}:{len(d)}' for i,d in S.items()))

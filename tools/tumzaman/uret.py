# kume.json + liste.json → sorular/tumzaman.txt (aynı kimliklerle, tüm zamanlar)
import sys,os;H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H)
import json,re,csv,glob,collections,math,unicodedata
exec(open(H+'temel.py').read().split('P=pd.read_pickle')[0].split('\n',1)[1].replace('import pandas as pd',''))
K=json.load(open(D+'kume.json'));S,NOT=K['S'],K['NOT'];WD=K['WD'];SB=json.load(open(H+'sabit.json'));LI=json.load(open(H+'liste.json'));KISI=json.load(open(D+'kisi.json'))
AD={'3140':'Ronaldo Nazário|ronaldo|r9|nazario|fenomen','8198':'Cristiano Ronaldo','5':''};AD.pop('5');AD.update(SB['ad'])
BANKA=json.loads(re.search(r'<script id="bankData" type="application/json">(.*?)</script>',open(sys.argv[1] if len(sys.argv)>1 else H+'../../index.html').read(),re.S).group(1));BID={p['id']:p for p in BANKA}
BA=collections.defaultdict(collections.Counter);KAC=collections.Counter()
for p in BANKA:
    for a in p['a']:v=a.split('|')[0];BA[n(v)][a]+=1;KAC[n(v)]+=1
AY={}
for f in glob.glob(D+'ay/*.csv'):
    for x in csv.DictReader(open(f)):AY[x['p'].split('/')[-1]]=x
for f in glob.glob(D+'sg/*.csv'):
    for x in csv.DictReader(open(f)):AY.setdefault(x['p'].split('/')[-1],{'tr':x.get('tr',''),'en':x.get('en',''),'trw':'','enw':'','mevki':''})
TMQ={str(v[0]):q for q,v in WD.items() if v[0]}
for f in glob.glob(D+'tmq/*.csv'):
    for x in csv.DictReader(open(f)):q=x['p'].split('/')[-1];TMQ.setdefault(x['tm'],q);WD.setdefault(q,[int(x['tm']),int(x['sl']),x['d'][:10]])
LB=collections.defaultdict(dict);LAD={}
for f in glob.glob(D+'ad/*.csv'):
    for x in csv.DictReader(open(f)):
        q=x['p'].split('/')[-1];LB[x['l']][q]=int(x['sl']);LAD.setdefault(x['tm'] if x['tm'].isdigit() else q,x['l']);WD.setdefault(q,[int(x['tm']) if x['tm'].isdigit() else None,int(x['sl']),x['d'][:10]])
        if x['tm'].isdigit():TMQ.setdefault(x['tm'],q)
def nrm(k):   # aynı kişinin tek anahtarı
    k=str(k)
    if k[:1]=='Q' and k in WD and WD[k][0]:return str(WD[k][0])
    return k
def temiz(x):return re.sub(r'\s*\(.*','',re.sub('[\u200b-\u200f\xa0]','',x or '')).strip()
def bilgi(k):
    q=k if k[:1]=='Q' else TMQ.get(k);a=AY.get(q,{});i=KISI.get(k,{})
    return dict(tr=temiz(a.get('tr')),en=temiz(a.get('en')),trw=temiz(a.get('trw')),enw=temiz(a.get('enw')),tm=temiz(i.get('ad')) or LAD.get(k,''),sl=WD[q][1] if q in WD else 6+min(40,i.get('mv',0)*.8),d=(WD[q][2] if q in WD else '') or i.get('d',''),turk=i.get('u')=='Türkiye' or 'Turk' in a.get('milli','') or 'T%C3%BCrkiye' in a.get('spor',''),wd=q in WD)
G_={}
def gor(k):
    if k in G_:return G_[k]
    if k[:2]=='N:':r=max(BA[n(k[2:])],key=lambda x:BA[n(k[2:])][x]).split('|') if n(k[2:]) in BA else [k[2:]];G_[k]=r;return r
    b=bilgi(k);ad=[b['tm'],b['enw'],b['en'],b['trw'],b['tr']]
    if k in AD:al=AD[k].split('|')
    else:
        al=[]
        for a in ad:
            if a and n(a) in BA and (' ' in a or b['sl']>=40):al=BA[n(a)].most_common(1)[0][0].split('|');break
        if not al:
            wd=[x for x in(ad[1],ad[3],ad[2],ad[4]) if x]
            if wd and b['tm'] and ' ' not in b['tm'] and len(wd[0].split())>=3:wd.insert(0,b['tm'])   # Ronaldão, Betão…
            tr=[x for x in(b['tr'],b['trw']) if x] if b['turk'] else []
            al=[(tr or [b['tm']] if b['tm'] and (not wd or any(n(b['tm'])==n(x) for x in wd) or ' ' in b['tm']) and not tr else tr or wd or [k])[0]]
        es=[x for x in ad+al[:1] if x and n(x)==n(al[0])];al[0]=max(es,key=lambda x:(sum(ord(c)>127 for c in x),x==al[0]))
    g={n(x) for x in al}
    for a in ad:
        if a and n(a) and n(a) not in g:g.add(n(a));al.append(a.replace('|',''))
    if al[0] in SB['isim']:v=SB['isim'][al[0]].split('|');al=v+[a for a in al[1:] if n(a) not in {n(x) for x in v}]
    G_[k]=al;return al
def un(k,c):
    if k[:2]=='N:':sl,y,t=10,1950,False
    else:b=bilgi(k);sl,y,t=b['sl'],int(b['d'][:4]) if b['d'][:4].isdigit() else 1960,b['turk']
    return ((1+sl)**1.5*(1.35 if y>=1978 else 1.15 if y>=1964 else .8 if y>=1945 else .6)*(1+KAC[n(gor(k)[0])])**.55*(2.2 if t else 1)*max(c,1)**.35)**1.25
def liste_k(a):
    if a in SB['kisi']:return SB['kisi'][a] and nrm(SB['kisi'][a]) or 'N:'+a
    return nrm(max(LB[a],key=LB[a].get)) if a in LB else eski_k(a)
# eski cevapları kişiye bağla
AK=collections.defaultdict(list)
for k,i in KISI.items():AK[n(temiz(i['ad']))].append(k)
for q in AY:
    for c in('tr','en','trw','enw'):
        if AY[q].get(c):AK[n(temiz(AY[q][c]))].append(nrm(q))
def eski_k(a):
    c={k for v in a.split('|')[:1] for k in AK.get(n(v),[])}
    return max(c,key=lambda k:bilgi(k)['sl']) if c else 'N:'+a.split('|')[0]
KRAL=TZ="Tüm zamanlar · 2026'ya kadar";Q_={}
for i in LI:
    if i not in S:S[i]={};NOT[i]=TZ
NOT.update({'eu-kral-GB1':"1992'den 2026'ya kadar",'eu-20-GB1':"1992'den 2026'ya kadar",'eu-kral-L1':"1963'ten 2026'ya kadar",'eu-el-final':"1998'den 2026'ya kadar · tek maçlık finaller, UEFA Kupası dahil",'eu-cl-final':"1956'dan 2026'ya kadar · Şampiyon Kulüpler Kupası dahil, seri penaltılar hariç"})
if 'slkral59' in BID:S['tm-slkral']={};NOT['tm-slkral']="1959'dan 2026'ya kadar"
cikti=[];rapor={}
ATLA=set(SB.get('atla',[]))
for i,d0 in S.items():
    if i in ATLA:continue
    p=BID[i];d=collections.Counter()
    for k,v in d0.items():d[nrm(k)]=max(d[nrm(k)],v)
    for a in LI.get(i,[]):d.setdefault(liste_k(a),10)
    ek=list(p['a'])+(BID['slkral59']['a'] if i=='tm-slkral' else [])
    yok=set(SB['cik'].get(i,[]))|set(SB['cik'].get('*',[]))
    med=sorted(d.values())[len(d)//2] if d else 10
    NA=collections.defaultdict(list)
    for k in d:
        for x in gor(k):NA[n(x)].append(k)
    kul={}
    for a in ek:   # eski cevap: kümede varsa ona bağla, yoksa ekle
        k=next((NA[n(x)][0] for x in a.split('|') if NA.get(n(x))),None)
        if k is None:k=eski_k(a);k='N:'+a.split('|')[0] if k in d else k;d[k]=med;NA[n(a.split('|')[0])].append(k)
        kul.setdefault(k,a)
    d={k:v for k,v in d.items() if not({gor(k)[0],k}&yok)}
    # aynı ad → tek cevap
    T={}
    for k in sorted(d,key=lambda k:-un(k,d[k])):T.setdefault(n(kul[k].split('|')[0] if k in kul else gor(k)[0]),k)
    sec=list(T.values());w={k:un(k,d[k]) for k in sec};tp=sum(w.values());r={k:33.3*math.log10(tp/v) for k,v in w.items()}
    lo,hi=min(r.values()),max(r.values());ust=min(97,62+1.3*len(r));r={k:12+(v-lo)/max(hi-lo,1e-9)*(ust-12) for k,v in r.items()}
    # eski cevaplar eski puanıyla kalır; yeniler aynı ölçeğe taşınır
    ESR={}   # puansız eski sorular bilinirlik sırasında
    for src in(p,BID.get('slkral59') if i=='tm-slkral' else None):
        if src:
            for a,v in zip(src['a'],src.get('r') or [14+48*j/max(1,len(src['a'])-1) for j in range(len(src['a']))]):ESR.setdefault(n(a.split('|')[0]),v)
    og={k:ESR[n(kul[k].split('|')[0])] for k in sec if k in kul and n(kul[k].split('|')[0]) in ESR}
    if len(og)>=4:
        mx,my=sum(r[k] for k in og)/len(og),sum(og.values())/len(og);sx=sum((r[k]-mx)**2 for k in og)
        b=min(1.15,max(.6,sum((r[k]-mx)*(og[k]-my) for k in og)/sx if sx else 1));r={k:min(97,max(12,min(my+b*(v-mx),(my+b*(v-mx)+v)/2))) for k,v in r.items()}   # efsaneler yalnız eski listenin ölçeğine sıkışmasın
    r.update(og)
    for ad_,pu in SB['puan'].get(i,{}).items():
        for k in sec:
            if gor(k)[0]==ad_:r[k]=pu
    if p.get('d','N')!='X' and i not in('eu-ku-16-bel','eu-kk-31-27','tm-sat15'):   # eskiden Normal olan soru cevap eklenince Niş'e düşmesin: en az 3 tanıdık cevap
        for k,t in zip(sorted(sec,key=lambda k:r[k])[:3],(24,32,38)):r[k]=min(r[k],t)
    cikti.append(f"## {i} | {p['q']} | {NOT[i]}")
    AL={k:([kul[k].split('|')[0]]+[x for x in kul[k].split('|')[1:]+gor(k) if n(x)!=n(kul[k].split('|')[0])] if k in kul else gor(k)) for k in sec}
    if any(n(AL[k][0])=='cristiano ronaldo' for k in sec):   # iki Ronaldo da varsa düz 'ronaldo' sorulsun
        for k in sec:
            if n(AL[k][0])=='ronaldo nazario':AL[k]=[a for a in AL[k] if n(a)!='ronaldo']
    for k in sorted(sec,key=lambda k:r[k]):
        al=[AL[k][0]];g={n(al[0])}
        for a in AL[k][1:]:
            if n(a) in g or not n(a):continue
            if any(o!=k and n(a) in {n(x) for x in AL[o]} and (r[o]<r[k] or n(AL[o][0])==n(a)) for o in sec):continue
            g.add(n(a));al.append(a)
        cikti.append('|'.join(al)+f' = {round(r[k])}')
    cikti.append('')
    rapor[i]={'eski':len(p['a']),'yeni':len(sec),'ek':[(AL[k][0],round(r[k]),k,round(d[k]),bilgi(k)['d'][:4] if k[:2]!='N:' else '',bilgi(k)['sl'] if k[:2]!='N:' else 0) for k in sorted(sec,key=lambda k:r[k]) if k not in kul]}
open(H+'../../sorular/tumzaman.txt','w').write('\n'.join(cikti));json.dump(rapor,open(D+'rapor.json','w'),ensure_ascii=False)
TRK=sorted({gor(k)[0] for v in rapor.values() for a,r_,k,m,y,sl in v['ek'] if k[:1].isdigit() and KISI.get(k,{}).get('u')=='Türkiye' and not bilgi(k)['wd']});json.dump(TRK,open(D+'trk.json','w'),ensure_ascii=False)
print(len(rapor),'soru · eski',sum(v['eski'] for v in rapor.values()),'→',sum(v['yeni'] for v in rapor.values()),'cevap · ek yok',[i for i,v in rapor.items() if not v['ek']])

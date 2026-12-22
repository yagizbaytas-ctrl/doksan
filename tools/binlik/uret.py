# kume.json → sorular/binlik.txt (veriden çıkan yeni sorular). Adlandırma ve puanlama tumzaman/uret.py'den gelir.
import os,sys
H2=os.path.dirname(os.path.abspath(__file__))+'/';T_=H2+'../tumzaman/';B='/home/user/binlik/'
IKI='2' in sys.argv[1:];__file__=T_+'uret.py';sys.argv=[sys.argv[0]]+[a for a in sys.argv[1:] if a.endswith('.html')]
exec(open(T_+'uret.py').read().split("KRAL=TZ=")[0])
exec(open(H2+'duzelt.py').read().replace('\nAD={','\nAD2={').replace('AD={k:v for k,v in AD.items() if v}','AD.update({k:v for k,v in AD2.items() if v})'))
SEC=SEC2 if IKI else SEC
K=json.load(open(B+'kume.json'));S=K['S'];SORU=K['SORU']
for q,v in K['WD'].items():
    if q not in WD or v[1]>=WD[q][1]:WD[q]=v
    if v[0]:TMQ.setdefault(str(v[0]),q)
KI2={k:v for k,v in json.load(open(B+'kisi.json')).items() if v.get('ad') and v['ad']!='nan'};KISI.update(KI2)
for f in glob.glob(B+'ay/*.csv'):
    for x in csv.DictReader(open(f)):AY.setdefault(x['p'].split('/')[-1],x)
AK.clear();G_.clear()
for k,i in KISI.items():
    if i.get('ad') and i['ad']==i['ad']:AK[n(temiz(i['ad']))].append(k)
for q in AY:
    for c in('tr','en','trw','enw'):
        if AY[q].get(c):AK[n(temiz(AY[q][c]))].append(nrm(q))
EKB=set();un0=un
def un(k,c):
    if k[:2]=='N:' and k[2:] in SLN:
        sl,y,t=SLN[k[2:]];return ((1+sl)**1.5*(1.35 if y>=1978 else 1.15 if y>=1964 else .8 if y>=1945 else .6)*(1+KAC[n(k[2:])])**.55*(2.2 if t else 1)*max(c,1)**.35)**1.25
    return un0(k,c)
def anahtar(a):
    k=eski_k(a)
    if k[:2]=='N:':EKB.add(a)
    if k[:2]!='N:' and not any(n(x)==n(a.split('|')[0]) for x in gor(k)[:1]):G_[k]=a.split('|')+[x for x in gor(k) if n(x) not in {n(y) for y in a.split('|')}]
    return 'N:'+a if k[:2]=='N:' else k
def adlar(k):
    if k[:2]=='N:' and '|' in k:
        v=k[2:].split('|');b=gor('N:'+v[0]);return b+[x for x in v if n(x) not in {n(y) for y in b}]
    return gor(k)
cikti=[];ozet=[]
for i,d0 in S.items():
    if i in ATLA or i not in SEC:continue
    d=collections.Counter()
    for k,v in d0.items():d[nrm(k)]=max(d[nrm(k)],v)
    med=sorted(d.values())[len(d)//2]
    var=collections.defaultdict(list)
    for k in d:
        for x in gor(k)[:1]:var[n(x)].append(k)
    for a in EKLE.get(i,[]):
        if any(n(x) in var for x in a.split('|')):continue
        k=anahtar(a);d.setdefault(k,med)
    yok={n(x) for x in CIK.get(i,[])}
    d={k:v for k,v in d.items() if n(adlar(k)[0]) not in yok}
    T={}
    for k in sorted(d,key=lambda k:-un(k if k[:2]!='N:' else 'N:'+k[2:].split('|')[0],d[k])):T.setdefault(n(adlar(k)[0]),k)
    sec=list(T.values());w={k:un(k if k[:2]!='N:' else 'N:'+k[2:].split('|')[0],d[k]) for k in sec};tp=sum(w.values());r={k:33.3*math.log10(tp/v) for k,v in w.items()}
    lo,hi=min(r.values()),max(r.values());ust=min(97,62+1.3*len(r));r={k:12+(v-lo)/max(hi-lo,1e-9)*(ust-12) for k,v in r.items()}
    if i not in NIS:
        for k,t in zip(sorted(sec,key=lambda k:r[k])[:3],(24,32,38)):r[k]=min(r[k],t)
    for ad_,pu in PUAN.get(i,{}).items():
        for k in sec:
            if adlar(k)[0]==ad_:r[k]=pu
    q,no=SORU[i];q=SORU_.get(i,q);no=NOT_.get(i,no)
    cikti.append(f"## {i} | {q} | {no}");AL={k:adlar(k) for k in sec}
    if any(n(AL[k][0])=='cristiano ronaldo' for k in sec):
        for k in sec:
            if n(AL[k][0])=='ronaldo nazario':AL[k]=[a for a in AL[k] if n(a)!='ronaldo']
    for k in sorted(sec,key=lambda k:r[k]):
        al=[AL[k][0]];g={n(al[0])}
        for a in AL[k][1:]:
            if n(a) in g or not n(a):continue
            if any(o!=k and n(a) in {n(x) for x in AL[o]} and (r[o]<r[k] or n(AL[o][0])==n(a)) for o in sec):continue
            g.add(n(a));al.append(a)
        cikti.append('|'.join(al)+f' = {round(r[k])}')
    cikti.append('');ozet.append((i,len(sec)))
open(H2+f'../../sorular/binlik{"-2" if IKI else ""}.txt','w').write('\n'.join(cikti))
print(len(ozet),'soru ·',sum(x for _,x in ozet),'cevap · bilinirliği yazılmamış:',sorted(a for a in EKB if a.split('|')[0] not in SLN))

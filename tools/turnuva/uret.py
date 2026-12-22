# Dünya Kupası + Euro oyuncu soruları → sorular/turnuva-veri.txt
#   python3 -I tools/turnuva/uret.py VERI_KLASORU index.html sorular/turnuva-veri.txt
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sorular import *
from kadro import *
import json,math
B=json.loads(re.search(r'<script id="bankData" type="application/json">(.*?)</script>',open(sys.argv[2]).read(),re.S).group(1))
B=[p for p in B if p['id'] not in S]
BA=collections.defaultdict(collections.Counter);KAC=collections.Counter()
for p in B:
    for a in p['a']:
        ad=a.split('|')[0];BA[n(ad)][a]+=1;KAC[n(ad)]+=1
def yeni(q,ad,sl,d,t):K[q]={'q':q,'tr':ad,'en':ad,'sl':sl,'d':d,'trw':ad,'enw':ad,'m':'','t':t}
yeni('PEDU','Eduardo Carvalho',28,'1982-09-19',"Portugal men's");yeni('PFAW','Abdelrahman Fawzi',22,'1909-08-11',"Egypt")
OZEL={('Eduardo','Portugal'):'PEDU'}
def bul(ad,ulke=None):
    if (ad,ulke) in OZEL:return OZEL[(ad,ulke)]
    c=NAD.get(n(ad),set())
    c={q for q in c if K[q]['d'][:4]>='1977'} or c
    if ulke:c={q for q in c if uy(q,ulke)} or c
    return max(c,key=lambda q:K[q]['sl']) if c else None
for i,ad in KADRO.items():
    qs=[bul(a,{'p':'Portugal','i':'Italy','e':'Spain','t':'Turk'}[i[0]]) for a in ad];assert all(qs),(i,[a for a,q in zip(ad,qs) if not q])
    S[i]=({'por2016':"Euro 2016'yı kazanan Portekiz kadrosundan bir oyuncu",'ita2020':"Euro 2020'yi kazanan İtalya kadrosundan bir oyuncu",'esp2024':"Euro 2024'ü kazanan İspanya kadrosundan bir oyuncu",'tr2016squad':"Türkiye'nin Euro 2016 kadrosundan bir oyuncu"}[i],'',{q:1 for q in qs})
def cik(i,*ad):
    for a in ad:
        for q in NAD[n(a)]:S[i][2].pop(q,None)
cik('tr2000squad','Mustafa Denizli');cik('ger1996','Berti Vogts');cik('fra2000','Roger Lemerre');cik('esp2012','Vicente del Bosque');cik('bra1994','Mário Zagallo');cik('den1992','Richard Møller Nielsen')
S['esp2012'][2][bul('Raúl Albiol')]=1
cik('dk-4kadro','Mário Zagallo','Sergio Agüero','Walter Saavedra')   # Zagallo sonrasında teknik direktör; Agüero 2022'de yok
for a in('Edinson Cavani','Ángel Di María','Luis Suárez'):S['dk-4kadro'][2][bul(a,'Uruguay' if a[0]!='Á' else 'Argentina')]=4
S['dk-penkac'][2].update({bul(a):1 for a in EKAD})
S['dk-afr'][2].update({bul('Patrick Mboma'):2,'PFAW':2})
# iki kupa: kazanan kadroların kesişimi
kz=lambda D_:set().union(*({q for q in TK[t] if uy(q,u) and n(K[q]['en']) not in('berti vogts x',)} for t,u in D_.items()))
w=kz({'w1934':'Italy','w1938':'Italy','w1950':'Uruguay','w1954':'Germany','w1966':'England','w1974':'Germany','w1982':'Italy','w1990':'Germany','w1998':'France','w2006':'Italy','w2010':'Spain','w2014':'Germany','w2018':'France'})
e=kz({'e1964':'Spain','e1968':'Italy','e1972':'Germany','e1980':'Germany','e1984':'France','e1996':'Germany','e2000':'France','e2008':'Spain','e2012':'Spain'})|set(S['ita2020'][2])
iki={q:1 for q in w&e};iki[bul('Raúl Albiol')]=1
e26={n(x.split('|')[0]) for p in B if p['id']=='esp2026' for x in p['a']}|{'alex grimaldo'}
iki.update({q:1 for q in S['esp2024'][2] if n(K[q]['en']) in e26 or n(K[q]['tr']) in e26})
S['iki-kupa']=("Hem Dünya Kupası hem Avrupa Şampiyonası kazanmış bir futbolcu","Oyuncu olarak, kadroda olması yeter · 2026'ya kadar",iki)
# ---- isimler ----
AD=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'adlar.json')))
def gorunen(q):
    k=K[q];ad=[re.sub(r' \(.*','',x) for x in(k['en'],k['enw'],k['tr'],k['trw'])]
    al=[]
    if q in AD:al=AD[q].split('|')
    else:
        for a in ad:
            if a and n(a) in BA and (' ' in a or k['sl']>=45):al=BA[n(a)].most_common(1)[0][0].split('|');break
        if not al:al=[next((x for x in(ad[2],ad[3]) if x and re.search('[şçıİğ]',x) and k['tr']!=k['en']),None) or ad[1] or ad[0]]
    es=[x for x in ad+al[:1] if n(x)==n(al[0])];al[0]=max(es,key=lambda x:(sum(ord(c)>127 for c in x),x==al[0]))   # aynı ad, aksanlı yazımı
    if q in AD:al[0]=AD[q].split('|')[0]
    g={n(x) for x in al}
    for a in ad:
        if a and n(a) not in g:g.add(n(a));al.append(a.replace('|',''))
    return al
UN={}
def un(q):
    k=K[q];y=int(k['d'][:4] or 1950);c=max([KAC[n(x)] for x in gorunen(q)[:1]])
    return (1+k['sl'])**1.5*(1.35 if y>=1978 else 1.15 if y>=1964 else .8 if y>=1945 else .6)*(1+c)**.55*(2.2 if 'Turk' in k['t'] or q in S['tr2016squad'][2] else 1)
SEC=sys.argv[4].split(',') if len(sys.argv)>4 else json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'secilen.json')))
PU=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'puan.json')))
cikti=[]
for i in SEC:
    q_,no,d=S[i];d={q:c for q,c in d.items() if q}
    w_={q:(un(q)*c**.45)**1.25 for q,c in d.items()};T=sum(w_.values());r={q:33.3*math.log10(T/v) for q,v in w_.items()}
    lo,hi=min(r.values()),max(r.values());ust=min(97,62+1.3*len(r));r={q:12+(v-lo)/max(hi-lo,1e-9)*(ust-12) for q,v in r.items()}
    for q in d:
        if (a:=gorunen(q)[0]) in PU.get(i,{}):r[q]=PU[i].pop(a)
    if PU.get(i):print('PUAN eşleşmedi',i,PU[i])
    cikti.append(f'## {i} | {q_} | {no}');gor=set()
    for q in sorted(d,key=lambda q:r[q]):
        al=gorunen(q);k=n(al[0])
        if len(al)>1:al=[al[0]]+[a for a in al[1:] if not any(n(a) in {n(x) for x in gorunen(o)} for o in d if o!=q and (o=='Q529207' or r[o]<r[q] or n(gorunen(o)[0])==n(a)))]
        if k in gor:print('AYNI AD',i,al,q);continue
        gor.add(k);cikti.append('|'.join(al)+f' = {round(r[q])}')
    cikti.append('')
open(sys.argv[3],'w').write('\n'.join(cikti))
json.dump({q:gorunen(q)+[K[q]['d'][:4],q] for i in SEC for q in S[i][2]},open(V+'/gorunen.json','w'),ensure_ascii=False)
print(len(SEC),'soru')

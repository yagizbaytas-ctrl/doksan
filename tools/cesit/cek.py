import csv,subprocess,sys,time,json,concurrent.futures as cf
C={}
for f in('/home/user/tumzaman/kulupler.csv','/home/user/binlik/kulupler.csv'):
    for x in csv.DictReader(open(f)):C[int(x['id'])]=(x['c'].split('/')[-1],x.get('cLabel',''))
json.dump(C,open('kulup.json','w'),ensure_ascii=False)
GOL=[131,418,985,31,11,631,281,148,5,46,506,12,6195,27,16,583,13,141,114,449]
HOC=[11,281,6195,12,398,13,1049,16,15,610,762,29,244,162,430,405,368,294,720,33]
def q(yol,s):
    for i in range(2):
        r=subprocess.run(['curl','-s','-m','25','-w','%{http_code}','-o',yol,'-G','https://query.wikidata.org/sparql','-H','Accept: text/csv','-A','trivia-check/1.0','--data-urlencode','query='+s],capture_output=True,text=True)
        if r.stdout=='200':return yol,sum(1 for _ in open(yol))
        time.sleep(2)
    return yol,'HATA '+r.stdout
L="OPTIONAL{?p rdfs:label ?en FILTER(LANG(?en)='en')} OPTIONAL{?p rdfs:label ?tr FILTER(LANG(?tr)='tr')}"
J=[(f'gol/{c}.csv',f"SELECT ?p ?x ?tm ?sl ?d ?en ?tr ?g ?m WHERE {{ ?x ps:P54 wd:{C[c][0]}; pq:P1351 ?g. FILTER(?g>=8) ?p p:P54 ?x; wikibase:sitelinks ?sl. OPTIONAL{{?x pq:P1350 ?m}} OPTIONAL{{?p wdt:P2446 ?tm}} OPTIONAL{{?p wdt:P569 ?d}} {L} }}") for c in GOL if c in C]
J+=[(f'hoca/{c}.csv',f"SELECT DISTINCT ?p ?sl ?en ?tr (YEAR(?s) AS ?y) WHERE {{ {{?p p:P6087 ?x. ?x ps:P6087 wd:{C[c][0]}.}} UNION {{wd:{C[c][0]} p:P286 ?x. ?x ps:P286 ?p.}} ?p wikibase:sitelinks ?sl. OPTIONAL{{?x pq:P580 ?s}} {L} }}") for c in HOC if c in C]
print('eksik kulüp',[c for c in GOL+HOC if c not in C])
with cf.ThreadPoolExecutor(3) as e:
    for r in e.map(lambda j:q(*j),J):print(*r,end=' · ',flush=True)

import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ortak import *
from kadro import *
ad=[a for v in KADRO.values() for a in v]+EKAD
ek=[a for a in dict.fromkeys(ad) if not NAD.get(n(a))]
alt={'Rafael Tolói':'Rafael Tolói','Nacho':'Nacho (footballer, born 1990)'}
print(len(ek),ek)
v=' '.join(f'"{a}"@{l}' for a in ek for l in('en','tr'))
T=open(V+'/eksik.rq').read();i=T.index('VALUES ?ad {');j=T.index('}',i)
open(V+'/eksik2.rq','w').write(T[:i]+'VALUES ?ad {'+v+T[j:])

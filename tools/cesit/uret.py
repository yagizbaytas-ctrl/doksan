# cesit/kume.json → sorular/cesit-2.txt. Adlandırma ve puanlama binlik/uret.py'den gelir.
import os
C2=os.path.dirname(os.path.abspath(__file__))+'/'
k_=open(C2+'../binlik/uret.py').read()
k_=k_.replace("H2=os.path.dirname(os.path.abspath(__file__))+'/'","H2=C2+'../binlik/'")
k_=k_.replace("SEC=SEC2 if IKI else SEC","exec(open(C2+'duzelt.py').read())")
k_=k_.replace("open(B+'k","open('/home/user/cesit/k").replace("sorular/binlik{\"-2\" if IKI else \"\"}.txt","sorular/cesit-2.txt")
k_=k_.replace("for f in glob.glob(B+'ay/*.csv')","import pickle\nfor q_,x_ in pickle.load(open('/home/user/cesit/ay.pkl','rb')).items():AY.setdefault(q_,x_)\nfor f in glob.glob(B+'ay/*.csv')")
k_=k_.replace("AK.clear();G_","for a_,b_ in json.load(open('/home/user/cesit/adsiz.json')).items():KISI[a_]={'ad':b_,'u':'','d':'','mv':0}\nAK.clear();G_")
k_=k_.replace("yok={n(x) for x in CIK.get(i,[])}","yok={n(x) for x in CIK.get(i,[])}|{n(adlar(k)[0]) for k in d if adlar(k)[0].lstrip('Q').isdigit()}")
exec(k_)

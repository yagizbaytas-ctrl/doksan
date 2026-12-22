# Turnuva soruları

1. Boş bir veri klasörüne martj42/international_results'tan `results.csv`, `goalscorers.csv`, `shootouts.csv`; jfjelstul/worldcup'tan `data-csv/*.csv` dosyalarını `wc_` önekiyle indir.
2. O klasörde `mkdir wd && bash cek.sh` (Wikidata kadroları), sonra `python3 -I ekcek.py VERI` ile eksik adların sorgusunu üret, sonucu `wd/x0001.csv` olarak kaydet.
3. `python3 -I tools/turnuva/uret.py VERI index.html sorular/turnuva-veri.txt`

`secilen.json` soru listesi, `puan.json` elle verilen puanlar, `adlar.json` elle verilen adlar. Euro 2016 Portekiz/Türkiye, Euro 2020 İtalya ve Euro 2024 İspanya kadroları `kadro.py` içinde elle yazılı (Wikidata'da eksik).

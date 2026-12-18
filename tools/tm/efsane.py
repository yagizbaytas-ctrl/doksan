#!/usr/bin/env python3
"""2012 öncesi efsaneleri (sorular/efsane-ek.txt) avrupa-1.txt'deki 2012–2026 "iki kulüp"
cevaplarıyla birleştirir → sorular/efsane-1.txt  (not: "tüm zamanlar").

Veri cevaplarının puanı, eklenen efsanelerin payı kadar kaydırılır: efsanelerin toplam payı L ise
veri cevabının payı (1-L) ile çarpılır (pay = 10^(-puan/33.3), en çok L=0.75).
"""
import math, re, sys, unicodedata
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
K = 33.3


def norm(s):
    s = s.replace('İ', 'i').replace('ı', 'i').replace('ð', 'd').replace('Ð', 'd').replace('ø', 'o')
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9 ]', '', ''.join(c for c in s if not unicodedata.combining(c))).strip()


def oku(f):
    qs, cur = {}, None
    for line in f.read_text(encoding='utf8').splitlines():
        line = line.strip()
        if not line or (line.startswith('#') and not line.startswith('##')):
            continue
        if line.startswith('##'):
            p = [x.strip() for x in line[2:].split('|')]
            cur = qs[p[0]] = {'q': p[1], 'n': p[2] if len(p) > 2 else '', 'a': []}
            continue
        m = re.match(r'^(.+?)\s*=\s*(\d+)$', line)
        cur['a'].append((m.group(1).strip(), int(m.group(2))))
    return qs


def pay(r): return 10 ** (-r / K)
def puan(s): return max(10, min(100, round(-K * math.log10(s))))


def main():
    ek = oku(KOK / 'sorular/efsane-ek.txt')
    veri = oku(KOK / 'sorular/avrupa-1.txt')
    out, yeni, uyari = [], 0, []
    for id_, e in ek.items():
        v = veri.get(id_)
        if v is None:
            yeni += 1
        mevcut = v['a'] if v else []
        isimler = {}
        for a, _ in mevcut:
            for x in a.split('|'):
                isimler[norm(x)] = a.split('|')[0]
        eklenen = []
        for a, r in e['a']:
            ad = a.split('|')[0]
            if norm(ad) in isimler:
                uyari.append(f'{id_}: {ad} zaten veride ({isimler[norm(ad)]}), atlandı')
                continue
            for x in a.split('|')[1:]:
                if norm(x) in isimler:
                    uyari.append(f'{id_}: "{x}" takma adı veride {isimler[norm(x)]} ile çakışıyor')
            eklenen.append((a, r))
        L = min(0.75, sum(pay(r) for _, r in eklenen))
        satir = [(a, puan(pay(r) * (1 - L))) for a, r in mevcut] + eklenen
        if len(satir) < 3:
            uyari.append(f'{id_}: {len(satir)} cevap, atlandı'); continue
        satir.sort(key=lambda x: x[1])
        out.append(f"## {id_} | {(v or e)['q']} | tüm zamanlar")
        out += [f'{a} = {r}' for a, r in satir] + ['']
    baslik = ['# Doksan · "iki kulüpte de oynamış" soruları, tüm zamanlar (efsaneler + 2012–2026 verisi)',
              '# Üretildi: tools/tm/efsane.py ← sorular/efsane-ek.txt + sorular/avrupa-1.txt · elle düzenleme efsane-ek.txt\'e', '']
    (KOK / 'sorular/efsane-1.txt').write_text('\n'.join(baslik + out), encoding='utf8')
    print(f'{sum(1 for x in out if x.startswith("##"))} soru ({yeni} yeni, gerisi genişletildi) → sorular/efsane-1.txt')
    print('\n'.join(uyari))


if __name__ == '__main__':
    main()

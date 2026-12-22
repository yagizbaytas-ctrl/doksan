# Doksan soru bankası üretici

Wikidata'dan (CC0) futbol soruları üretir. Her cevaba Wikipedia görüntülemelerinden hesaplanan
sabit bir bilinirlik puanı (`r`, 10–100) verir ve soruyu Normal/Niş olarak etiketler (`d`).

## Akış

```bash
cd tools/bank
node uret.mjs                       # 1) aday sorular: out/aday-TARİH.json + .md
# 2) out/aday-TARİH.md raporunu oku, .json içinde düzelt:
#      istemediğin soru → "onay": false
#      yanlış cevap     → "sil": ["İsim"]
node birlestir.mjs out/aday-TARİH.json --kuru   # 3) ne olacağını gör
node birlestir.mjs out/aday-TARİH.json          # 4) ../../index.html'e yaz
node test/test.mjs                              # ağsız testler
```

İlk çalıştırma birkaç dakikadan uzun sürebilir (30 kulüp kadrosu ve ~binlerce oyuncunun görüntüleme
verisi). Her yanıt `cache/` klasörüne yazılır; tekrar çalıştırınca ağa yeniden gidilmez. Verileri
tazelemek için `cache/` klasörünü sil.

Seçenekler: `--pv-yok` (görüntüleme yerine yalnızca dil sayısı, hızlı ama kaba), `--sadece=ku,kk`,
`--K=33.3` (puan eğrisinin eğimi).

Proxy arkasındaysan Node'un yerleşik `fetch`'i için: `NODE_USE_ENV_PROXY=1 node uret.mjs`.

## Şablonlar

| Kod | Soru | Cevap |
|---|---|---|
| `ku` | Galatasaray'da forma giymiş bir Brezilyalı futbolcu | oyuncu |
| `kk` | Hem Galatasaray hem Fenerbahçe formasını giymiş bir futbolcu | oyuncu |
| `kg` | Beşiktaş'ta forma giymiş bir kaleci | oyuncu |
| `kh` | Trabzonspor'u çalıştırmış bir teknik direktör | kişi |
| `ok` | Lionel Messi'nin forma giydiği bir kulüp | kulüp |
| `hk` | José Mourinho'nun çalıştırdığı bir kulüp | kulüp |
| `od` | Ballon d'Or kazanmış bir Hollandalı futbolcu | oyuncu |

Kulüp, ülke ve ödül listesi `params.mjs` içindedir. Yeni kulüp eklemek tek satırdır.

## Puan

`w = (1+görüntüleme_tr)^0.6 · (1+görüntüleme_en)^0.3 · (1+dil_sayısı)^0.1`, soru içinde pay
`s = w/Σw`, puan `r = 33.3·log10(1/s)` (10–100). Her 10 kat nadirlik ≈ 33 puan. Oyundaki "1/N"
göstergesi `10^(r/33.3)`. Bankadaki `r` cevabın listedeki sırasından ve
listenin uzunluğundan bağımsız. Oyun bunu gösterirken soru içinde açar: en az bilinen cevap her soruda 100 puan
verir, en bilinenin puanı aynı kalır. Boş kalan kademeye en yakın cevap çekilir, sıra bozulmaz; o yüzden her sorunun
en az 5 cevabı olmalı (`index.html` → `puanlar`).

**Bankadaki 1000 sorunun puanı artık elle gözden geçirilmiş tablodan gelir** (Aralık 2026): `tools/bakim/puan-tablo.txt`
her cevabın o soru bağlamında Türkiye'deki bilinirliğini, `tools/bakim/puan-bilinirlik.txt` futbolcuların genel bilinirliğini
tutar. Bankaya cevap ekleyen ya da silen her işten sonra `node tools/bakim/puanlar.mjs` çalıştırılır; tabloda olmayan cevabı
bilinirlikten puanlar, tabloda olmayan soruya dokunmaz. Bir puanı değiştirmek için tablodaki sayı düzeltilip betik yeniden
çalıştırılır. Yukarıdaki formül yalnızca yeni üretilen soruların ilk puanıdır.

Normal soru: en az 15 cevap ve puanı 50'nin altında en az 5 cevap. Gerisi Niş.

## Bilinen sınırlar (insan kontrolü gerekir)

- Wikidata'daki "oynadığı takım" (P54) kiralık dönemleri de içerir; "forma giymiş" sorularında bu sorun değil.
- Eski ve az bilinen oyuncularda veri eksik olabilir. Birleştirme, mevcut sorudaki Wikidata'da bulunmayan
  cevapları silmez, 50 puanla korur.
- Oyuncu/hoca adına otomatik eklenen Türkçe ek yazıma göre tahmin edilir (Zidane'ın / Zidane'nin);
  raporda ⚠️ ile işaretlidir.

## Sesletim takma adları

Yeni soru ekledikten sonra `node sesletim.mjs` çalıştırın: "çeko", "ziko", "şumaher" gibi okunduğu gibi yazılan adları bankadaki bütün sorulara takma ad olarak ekler (tekrar çalıştırmak zararsızdır).

Oyundaki eşleştirme kodunu değiştirdiysen `node test/eslesme.mjs` ile dene: "4-4-2", "the gunners", "anfield stadı", "serie b" gibi örnekler gerçek bankayla kontrol edilir.

## Elle yazılan sıralı sorular

En hızlı yol: cevapları en bilinenden en az bilinene doğru yaz, puanı araç versin.

```
## dizilis | Bir saha dizilişi | 4-4-2 gibi, rakamla yaz | 10
4-4-2, 4-3-3, 4-2-3-1, 4-3-2-1|Yılbaşı ağacı, 4-6-0=80
```

- Başlık: `id | soru | not | ilk cevabın puanı`. Satırlar virgülle ayrılır; `|` takma ad, `=80` elle puan.
- Takma adlar bankadaki aynı addan tamamlanır. Aynı adlı başka biriyse başına `!` koy: `!Viola|La Viola`.
- `node sirali.mjs ../../sorular/sirali-1.txt --baslangic=YYYY-AA-GG` → `node birlestir.mjs out/elle-sirali-1.json` → `node sesletim.mjs`
- `--baslangic` yayın gününün ertesi olmalı; yoksa o günkü günlük soruları oyuncuya göre değişir. Günlük sorular geçmiş günlerden hesaplandığı için bankadan soru silmek sonraki günlerin sorularını da biraz değiştirir.

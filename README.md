# Röveşata

Futbol bilgi oyunu. Soruya bir isim yaz; ne kadar az kişinin aklına gelirse gol o kadar güzel olur: Boş kale, Plase, Kafa, Vole, Röveşata. (Eski adı Doksan; kayıtlı seriler silinmesin diye tarayıcıdaki `doksan-` kayıt adları değişmedi.)

- **Oyna:** GitHub Pages adresini telefonda aç, "Ana Ekrana Ekle" de; uygulama gibi açılır.
- **Günlük mod:** her gün herkese aynı 7 soru. Sorulan soru yaklaşık 4 ay geri gelmez.
- **Meydan okuma:** maç bitince arkadaşına bağlantı gönder; aynı 7 soruyu oynar, her sorudan sonra senin cevabını görür. Sonuç bağlantının içinde taşınır, sunucu yoktur.
- **Arkadaşlarla canlı:** oda kur, kodu paylaş. Bağlantı oyuncular arasında doğrudan (PeerJS); oda sahibinin ekranı açık kalmalı.

Her doğru cevapta o seviyeye uyan bir efsane gol oynar (`sahne.js`, 100 gol). Goller rastgele çekilir, soru ya da cevap bir takımla ilgiliyse o takımın golü öne geçer. Görünüm `tema.css`, yazı tipleri `yazi/` içinde (Sofia Sans ve Sofia Sans Extra Condensed, SIL Open Font License). Yeni gol eklerken `TKG` tablosuna takımını da yaz.

Soru bankası (1025 soru) `index.html` içinde. Soru üretme araçları `tools/`, elle yazılmış ve üretilmiş sorular `sorular/` klasöründe.

İlk maçtan önceki deneme sorusu (`ilkDakika`), seriyi koruyan yedek oyuncu (`yedek`) ve meydan okuma (`meydan`) `index.html` içindeki `OZELLIK` satırında tek tek kapatılabilir.

Bir şey değiştirdikten sonra: `node tools/bank/test/test.mjs` (araçlar), `node tools/bank/test/eslesme.mjs` (yazım toleransı), `node tools/bank/test/gunluk.mjs` (günlük sorular tekrarlanmasın), `node tools/bank/test/ozellik.mjs` (seri ve meydan okuma bağlantısı) ve `node tools/bank/test/puan.mjs` (her soruda en az 5 cevap, 5 kademenin hepsi ve 100 puanlık cevap var).

Üretilen soruların cümleleri resmî kalıyor; bankaya soru ekledikten sonra `node tools/bakim/dil.mjs` onları konuşma diline çevirir (yalnızca soru metni ve not değişir).

## Turnuva sorularının kaynakları

Dünya Kupası ve Avrupa Şampiyonası soruları (`sorular/turnuva.txt`, `sorular/turnuva-veri.txt`) `tools/turnuva/` ile üretildi:

- Maçlar, goller, seri penaltılar: [martj42/international_results](https://github.com/martj42/international_results) (CC0)
- Kadrolar, doğum tarihleri, adlar: [Wikidata](https://www.wikidata.org) (CC0)
- Kırmızı kartlar, kaçan seri penaltılar, teknik direktörler (1930–2022): [The Fjelstul World Cup Database](https://www.github.com/jfjelstul/worldcup), © 2023 Joshua C. Fjelstul, Ph.D., [CC-BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode). Bu verilerden derlenen `dk-kirmizi`, `dk-penkac` ve `dk-hoca2` soruları değiştirilerek (Türkçe adlar, puanlar, eklenen takma adlar) aynı lisansla paylaşılıyor.

## Tüm zamanlar sorularının kaynakları

Önceden 2012–2026 ile sınırlı olan kulüp, takım arkadaşı, uyruk, doğum yeri, transfer ve gol krallığı soruları (`sorular/tumzaman.txt`) `tools/tumzaman/` ile tüm zamanlara açıldı:

- Kulüp kayıtları, milli takımlar, doğum yerleri, adlar: [Wikidata](https://www.wikidata.org) (CC0)
- Sezonluk maç ve transfer verileri: [salimt/football-datasets](https://github.com/salimt/football-datasets) ve [dcaribou/transfermarkt-datasets](https://github.com/dcaribou/transfermarkt-datasets) (kaynağı Transfermarkt)
- `liste.json` ve `sabit.json`: elle eklenen, çıkarılan ve puanı elle verilen isimler

Hat-trick, derbi golü, ilk 11 gibi maç maç kayıt isteyen sorular 2012 ve sonrasıyla sınırlı; daha eskisi için açık ve eksiksiz veri yok.

## 1000 soruya çıkarken

- `sorular/sirali-1..3.txt`: elle yazılan 142 soru, "çok bilinenden az bilinene" sıralı. `tools/bank/sirali.mjs` ile çevrilir.
- `sorular/binlik.txt`: `tools/binlik/` ile Wikidata ve Transfermarkt kaynaklı verilerden üretilen 35 soru (kaynaklar yukarıdaki bölümle aynı).
- `tools/bakim/bescevap.mjs`: 5'ten az cevabı olan 55 soruyu çıkardı. Yerlerine `sorular/binlik-2.txt` (`python3 tools/binlik/uret.py 2`, 49 soru) ve `sorular/sirali-4.txt` (elle yazılan 6 soru) geldi.
- `tools/bakim/tekille.mjs`: aynı şeyi soran 44 soruyu birleştirdi.
- `tools/bakim/tamir2.mjs`, `tamir3.mjs`: eski listelere eksik efsaneleri ve 2026 transferlerini ekledi, yanlış kulüp kayıtlarını sildi.
- `tools/tumzaman/temel.py` içindeki `GELMEDI` (Wikidata'daki yanlış kulüp kayıtları) ve `GELEN` (elle doğrulanan 2026 transferleri) yeni üretimlerde de geçerli.

Elle yazılan listelerin bir kısmı hafızadan derlendi; yanlış ya da eksik cevap görürsen düzeltilmesi gereken yer orası.

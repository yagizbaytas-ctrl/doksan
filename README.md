# Doksan

Futbol bilgi yarışması. Soruya en az bilinen doğru cevabı ver: Burun Dibi'nden Doksan'a.

- **Oyna:** GitHub Pages adresini telefonda aç, "Ana Ekrana Ekle" de; uygulama gibi açılır.
- **Günlük mod:** her gün herkese aynı 7 soru.
- **Arkadaşlarla canlı:** oda kur, kodu paylaş. Bağlantı oyuncular arasında doğrudan (PeerJS); oda sahibinin ekranı açık kalmalı.

Soru bankası `index.html` içinde. Soru üretme araçları `tools/`, elle yazılmış ve üretilmiş sorular `sorular/` klasöründe.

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

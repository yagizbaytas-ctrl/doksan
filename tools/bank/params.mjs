// Soru şablonlarının parametreleri. Yeni kulüp/ülke/ödül eklemek için buraya bir satır yeter.
// ara: Wikidata'da aranacak (İngilizce) ad. Yanlış öğe bulunursa q:'Q…' ile elle sabitle.
// bulunma/belirtme: Türkçe ekli halleri (okunuşa göre elle yazıldı).

export const KULUPLER = [
  // Türkiye
  { key: 'gs',  ad: 'Galatasaray',  ara: 'Galatasaray',  bulunma: "Galatasaray'da",  belirtme: "Galatasaray'ı",  tr: true },
  { key: 'fb',  ad: 'Fenerbahçe',   ara: 'Fenerbahçe',   bulunma: "Fenerbahçe'de",   belirtme: "Fenerbahçe'yi",  tr: true },
  { key: 'bjk', ad: 'Beşiktaş',     ara: 'Beşiktaş',     bulunma: "Beşiktaş'ta",     belirtme: "Beşiktaş'ı",     tr: true },
  { key: 'ts',  ad: 'Trabzonspor',  ara: 'Trabzonspor',                bulunma: "Trabzonspor'da",  belirtme: "Trabzonspor'u",  tr: true },
  { key: 'ibfk', ad: 'Başakşehir',  ara: 'İstanbul Başakşehir F.K.',   bulunma: "Başakşehir'de",   belirtme: "Başakşehir'i",   tr: true },
  { key: 'bursa', ad: 'Bursaspor',  ara: 'Bursaspor',                  bulunma: "Bursaspor'da",    belirtme: "Bursaspor'u",    tr: true },
  { key: 'goz', ad: 'Göztepe',      ara: 'Göztepe S.K.',               bulunma: "Göztepe'de",      belirtme: "Göztepe'yi",     tr: true },
  { key: 'sivas', ad: 'Sivasspor',  ara: 'Sivasspor',                  bulunma: "Sivasspor'da",    belirtme: "Sivasspor'u",    tr: true },
  { key: 'kays', ad: 'Kayserispor', ara: 'Kayserispor',                bulunma: "Kayserispor'da",  belirtme: "Kayserispor'u",  tr: true },
  { key: 'ant', ad: 'Antalyaspor',  ara: 'Antalyaspor',                bulunma: "Antalyaspor'da",  belirtme: "Antalyaspor'u",  tr: true },
  // Avrupa
  { key: 'rm',  ad: 'Real Madrid',        ara: 'Real Madrid CF',              bulunma: "Real Madrid'de",        belirtme: "Real Madrid'i" },
  { key: 'bar', ad: 'Barcelona',          ara: 'FC Barcelona',                bulunma: "Barcelona'da",          belirtme: "Barcelona'yı" },
  { key: 'atm', ad: 'Atlético Madrid',    ara: 'Atlético Madrid',             bulunma: "Atlético Madrid'de",    belirtme: "Atlético Madrid'i" },
  { key: 'mu',  ad: 'Manchester United',  ara: 'Manchester United F.C.',      bulunma: "Manchester United'da",  belirtme: "Manchester United'ı" },
  { key: 'mci', ad: 'Manchester City',    ara: 'Manchester City F.C.',        bulunma: "Manchester City'de",    belirtme: "Manchester City'yi" },
  { key: 'liv', ad: 'Liverpool',          ara: 'Liverpool F.C.',              bulunma: "Liverpool'da",          belirtme: "Liverpool'u" },
  { key: 'che', ad: 'Chelsea',            ara: 'Chelsea F.C.',                bulunma: "Chelsea'de",            belirtme: "Chelsea'yi" },
  { key: 'ars', ad: 'Arsenal',            ara: 'Arsenal F.C.',                bulunma: "Arsenal'de",            belirtme: "Arsenal'i" },
  { key: 'tot', ad: 'Tottenham',          ara: 'Tottenham Hotspur F.C.',      bulunma: "Tottenham'da",          belirtme: "Tottenham'ı" },
  { key: 'bay', ad: 'Bayern Münih',       ara: 'FC Bayern Munich',            bulunma: "Bayern Münih'te",       belirtme: "Bayern Münih'i" },
  { key: 'bvb', ad: 'Borussia Dortmund',  ara: 'Borussia Dortmund',           bulunma: "Borussia Dortmund'da",  belirtme: "Borussia Dortmund'u" },
  { key: 'juv', ad: 'Juventus',           ara: 'Juventus FC',                 bulunma: "Juventus'ta",           belirtme: "Juventus'u" },
  { key: 'mil', ad: 'Milan',              ara: 'AC Milan',                    bulunma: "Milan'da",              belirtme: "Milan'ı" },
  { key: 'int', ad: 'Inter',              ara: 'Inter Milan',                 bulunma: "Inter'de",              belirtme: "Inter'i" },
  { key: 'rom', ad: 'Roma',               ara: 'AS Roma',                     bulunma: "Roma'da",               belirtme: "Roma'yı" },
  { key: 'nap', ad: 'Napoli',             ara: 'SSC Napoli',                  bulunma: "Napoli'de",             belirtme: "Napoli'yi" },
  { key: 'psg', ad: 'PSG',                ara: 'Paris Saint-Germain F.C.',    bulunma: "PSG'de",                belirtme: "PSG'yi" },
  { key: 'aja', ad: 'Ajax',               ara: 'AFC Ajax',                    bulunma: "Ajax'ta",               belirtme: "Ajax'ı" },
  { key: 'por', ad: 'Porto',              ara: 'FC Porto',                    bulunma: "Porto'da",              belirtme: "Porto'yu" },
  { key: 'ben', ad: 'Benfica',            ara: 'S.L. Benfica',                bulunma: "Benfica'da",            belirtme: "Benfica'yı" },
];

export const ULKELER = [
  { key: 'tur', ara: 'Turkey',        sifat: 'Türk' },
  { key: 'bra', ara: 'Brazil',        sifat: 'Brezilyalı' },
  { key: 'arg', ara: 'Argentina',     sifat: 'Arjantinli' },
  { key: 'fra', ara: 'France',        sifat: 'Fransız' },
  { key: 'ger', ara: 'Germany',       sifat: 'Alman' },
  { key: 'ita', ara: 'Italy',         sifat: 'İtalyan' },
  { key: 'esp', ara: 'Spain',         sifat: 'İspanyol' },
  { key: 'por', ara: 'Portugal',      sifat: 'Portekizli' },
  { key: 'ned', ara: 'Netherlands',   sifat: 'Hollandalı' },
  { key: 'bel', ara: 'Belgium',       sifat: 'Belçikalı' },
  { key: 'eng', ara: 'England',       sifat: 'İngiliz' },
  { key: 'cro', ara: 'Croatia',       sifat: 'Hırvat' },
  { key: 'srb', ara: 'Serbia',        sifat: 'Sırp' },
  { key: 'uru', ara: 'Uruguay',       sifat: 'Uruguaylı' },
  { key: 'col', ara: 'Colombia',      sifat: 'Kolombiyalı' },
  { key: 'nga', ara: 'Nigeria',       sifat: 'Nijeryalı' },
  { key: 'sen', ara: 'Senegal',       sifat: 'Senegalli' },
  { key: 'cmr', ara: 'Cameroon',      sifat: 'Kamerunlu' },
  { key: 'civ', ara: 'Ivory Coast',   sifat: 'Fildişili' },
  { key: 'gha', ara: 'Ghana',         sifat: 'Ganalı' },
  { key: 'mar', ara: 'Morocco',       sifat: 'Faslı' },
  { key: 'alg', ara: 'Algeria',       sifat: 'Cezayirli' },
  { key: 'egy', ara: 'Egypt',         sifat: 'Mısırlı' },
  { key: 'rou', ara: 'Romania',       sifat: 'Romen' },
  { key: 'cze', ara: 'Czech Republic', sifat: 'Çek' },
  { key: 'pol', ara: 'Poland',        sifat: 'Polonyalı' },
  { key: 'swe', ara: 'Sweden',        sifat: 'İsveçli' },
  { key: 'den', ara: 'Denmark',       sifat: 'Danimarkalı' },
  { key: 'nor', ara: 'Norway',        sifat: 'Norveçli' },
  { key: 'bih', ara: 'Bosnia and Herzegovina', sifat: 'Bosnalı' },
  { key: 'gre', ara: 'Greece',        sifat: 'Yunan' },
  { key: 'mex', ara: 'Mexico',        sifat: 'Meksikalı' },
  { key: 'usa', ara: 'United States', sifat: 'Amerikalı' },
  { key: 'jpn', ara: 'Japan',         sifat: 'Japon' },
  { key: 'kor', ara: 'South Korea',   sifat: 'Güney Koreli' },
  { key: 'aut', ara: 'Austria',       sifat: 'Avusturyalı' },
  { key: 'sui', ara: 'Switzerland',   sifat: 'İsviçreli' },
  { key: 'rus', ara: 'Russia',        sifat: 'Rus' },
  { key: 'ukr', ara: 'Ukraine',       sifat: 'Ukraynalı' },
  { key: 'geo', ara: 'Georgia', sifat: 'Gürcü' },
];

export const ODULLER = [
  { key: 'bdo',   ad: "Ballon d'Or",                    ara: "Ballon d'Or" },
  { key: 'fifa',  ad: 'FIFA Yılın Oyuncusu ödülünü',    ara: 'FIFA World Player of the Year' },
  { key: 'altay', ad: 'Avrupa Altın Ayakkabı',          ara: 'European Golden Shoe' },
  { key: 'gboy',  ad: 'Golden Boy ödülünü',             ara: 'Golden Boy (award)' },
  { key: 'wcgb',  ad: 'Dünya Kupası Altın Top ödülünü', ara: 'FIFA World Cup Golden Ball' },
  { key: 'wcgs',  ad: 'Dünya Kupası Altın Ayakkabı ödülünü', ara: 'FIFA World Cup Golden Boot' },
];

// Şablon başına cevap sayısı sınırları (dışındakiler elenir)
export const SINIR = {
  ku: [3, 120],   // kulüp × uyruk
  kk: [3, 120],   // kulüp × kulüp
  kg: [3, 120],   // kulüpte kaleci
  kh: [4, 120],   // kulübü çalıştıran teknik direktörler
  ok: [4, 40],    // oyuncunun kulüpleri
  hk: [4, 40],    // teknik direktörün kulüpleri
  od: [3, 120],   // ödül (ve ödül × uyruk)
};
export const UNLU_OYUNCU = 80;   // "X'in forma giydiği bir kulüp" için kaç ünlü oyuncu
export const UNLU_HOCA = 40;

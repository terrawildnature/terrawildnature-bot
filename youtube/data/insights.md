# YouTube büyüme raporu — 2027-01-02 23:04 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **145**, toplam izlenme 246349, video 288
- Abone değişimi: son 1 gün 5, son 7 gün 16 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **992** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.40). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 32 | 798 | 19302 |
| 2026-11-30 | 26 | 917 | 20942 |
| 2026-12-07 | 35 | 1007 | 30365 |
| 2026-12-14 | 33 | 1007 | 32276 |
| 2026-12-21 | 33 | 990 | 29935 |
| 2026-12-28 | 20 | 972 | 19197 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| uzaklas | 2 | 1068 | %0 | %39 | 1.00 | trial |
| yakindan | 6 | 1032 | %0 | %37 | 0.32 | active |
| reels | 5 | 1002 | %0 | %34 | 0.40 | active |
| tahmin | 7 | 998 | %0 | %37 | 0.00 | active |
| docmini | 4 | 998 | %0 | %39 | 0.50 | trial |
| bilmece | 11 | 997 | %0 | %30 | 0.67 | active |
| fragman | 5 | 977 | %0 | %31 | 0.60 | active |
| piksel | 4 | 976 | %0 | %33 | 0.26 | active |
| hizli | 3 | 942 | %0 | %42 | 0.00 | trial |
| mini | 9 | 938 | %11 | %36 | 0.52 | active |
| gercek | 2 | 769 | %0 | %32 | 0.00 | active |
| top3 | 2 | 483 | %50 | %43 | 0.00 | active |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 16 | 11 | 1002 | %0 | %34 | 0.27 |  |
| 23 | 13 | 999 | %0 | %33 | 0.45 |  |
| 19 | 13 | 998 | %0 | %35 | 0.34 |  |
| 13 | 11 | 962 | %9 | %36 | 0.30 |  |
| 11 | 12 | 954 | %8 | %36 | 0.64 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 60 | 992 | %3 | %34 | 0.40 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| sürüngen | 9 | 1004 | %0 | %35 | 0.44 |  |
| balık | 1 | 999 | %0 | %80 | 0.00 |  |
| memeli | 19 | 997 | %5 | %32 | 0.31 |  |
| kuş | 26 | 982 | %0 | %34 | 0.45 |  |
| amfibi | 4 | 965 | %0 | %35 | 0.51 |  |
| böcek/örümcek | 1 | 108 | %100 |  |  |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| düz | 11 | 1002 | %0 | %35 | 0.45 |  |
| soru (?) | 29 | 997 | %0 | %34 | 0.31 |  |
| ünlem (!) | 20 | 966 | %10 | %35 | 0.51 |  |

## Süre

| Süre | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 45+ sn | 20 | 1002 | %0 | %33 | 0.56 |  |
| 25-34 sn | 7 | 998 | %14 | %40 | 0.00 |  |
| 35-44 sn | 33 | 977 | %3 | %35 | 0.39 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.51), top3 (active, ağırlık 0.31), piksel (active, ağırlık 0.65), yakindan (active, ağırlık 0.87), reels (active, ağırlık 1.02), mini (active, ağırlık 1.16), gercek (active, ağırlık 0.5), docmini (trial, ağırlık 1.2), bilmece (active, ağırlık 1.68), fragman (active, ağırlık 1.45), hizli (trial, ağırlık 1.2), uzaklas (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-12-23T08:03 mini 108 izl. — İmparator Akrebi: Bu kara akrep mor ötesi ışıkta p — **başlık uzun**
- 2026-12-23T10:04 top3 50 izl. — Lekeli Su Samuru: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1130 izl. — uzaklas — 11:00 — kuş — Bu Devasa Kuşu Öldürene 12 Yıl Hapis Veriliyor #shorts
- 1080 izl. — yakindan — 19:00 — kuş — Kahkaha Atan Bu Kuş Zehirli Yılan Yiyor. Adı Ne? #shorts
- 1037 izl. — yakindan — 13:00 — kuş — Bu Baykuş Karın Altındaki Avı Duyuyor. Adını Biliyor musun? 
- 1034 izl. — yakindan — 23:00 — kuş — Bu Kuş Denizde Avlanıyor Ama Uçamıyor. Adını Biliyor musun? 
- 1031 izl. — yakindan — 23:00 — sürüngen — Bu Rengarenk Yılanın Zehri Bir İnsanı Öldürebilir. Kim Bu? #
- 1030 izl. — yakindan — 16:00 — memeli — Bu Kemirgen Zehirli Kurbağayı Yiyor. Adını Biliyor musun? #s
- 1026 izl. — hizli — 16:00 — memeli — Bu Eşek Akrabası Saatte 70 km Koşuyor. Adını Biliyor musun? 
- 1020 izl. — bilmece — 23:00 — memeli — Erkeği ve Dişisi Birbirine Hiç Benzemeyen Antilop #shorts

## Belgeseller

Son 7 günde tüm belgesellerin izlenmesi: **176** (önceki 7 gün 54).

Gösterim/TO: YouTube'un küçük resmi kaç kez gösterdiği ve tıklanma oranı (Reporting API, 1-2 gün gecikmeli). TO %3'ün altındaysa kapak/başlık zayıf; Ort. izlenen 4 dk'nın altındaysa içerik/açılış zayıf.

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Gösterim | TO | Abone | Başlık |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-02 | 61 | 995 | 0.0 | 30 | 4.2 dk (%14) | 22 | %4.55 | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 56 | 409 | 0.0 | 29 |  | 159 | %2.52 |  | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 52 | 122 | 0.0 | 30 |  | 99 | %4.04 |  | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 49 | 333 | 0.2 | 28 |  | 168 | %4.76 |  | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 45 | 135 | 0.0 | 29 |  | 130 | %0.0 |  | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 42 | 258 | 0.0 | 29 |  | 201 | %4.48 |  | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 38 | 170 | 0.2 | 31 |  | 722 | %1.94 |  | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 35 | 161 | 0.0 | 29 |  | 4572 | %1.71 |  | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 31 | 282 | 0.2 | 27 |  | 13908 | %1.07 |  | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 28 | 361 | 0.8 | 29 |  | 10246 | %1.38 |  | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |
| 2026-12-09 | 24 | 18 | 0.0 | 30 |  | 826 | %0.61 |  | Dünyanın En Uzun Göçünü Yapan Hayvanlar [5C1vnaBjHs4] |
| 2026-12-12 | 21 | 95 | 0.3 | 11 |  | 715 | %2.8 |  | Dünyanın En Garip Görünümlü Hayvanları: Bunlar Gerçek mi? [troNkjrFRkM] |
| 2026-12-16 | 17 | 28 | 0.3 | 11 |  | 913 | %1.64 |  | Türkiye'de Karşılaşabileceğiniz En Tehlikeli 10 Hayvan [kRLuEEkkwrU] |
| 2026-12-19 | 14 | 10 | 0.3 | 11 |  | 331 | %0.91 |  | Isırığı En Güçlü Hayvanlar: İnsan Kaçıncı Sırada? [a0qvy2sh8rc] |
| 2026-12-23 | 10 | 44 | 2.8 | 11 |  | 1711 | %1.52 |  | Türkiye Denizlerinde Yaşayan En Tuhaf Canlılar [A3LpDw0LqrI] |
| 2026-12-26 | 7 | 61 | 10.2 | 11 |  | 3667 | %1.34 |  | Dünyanın En Zeki Hayvanları: Bir Karga Telden Kanca Yaptı [5rQvpzDDlX4] |
| 2026-12-30 | 3 | 69 | 23.0 | 11 |  | 472 | %1.06 |  | Türkiye'nin En Renkli Hayvanları: Bunları Hiç Gördünüz mü? [Qx84TjSo2l8] |
| 2027-01-02 | 0 | 2 |  | 11 |  |  |  |  | Dünyanın En Gürültülü Hayvanları: Bir Karides Bile Var [zOzqT4O4jiM] |

## Geçmiş kararlar

- 2026-11-30 01:44 grup Short'a çevrilmiyor: deniz omurgasızı (medyan 144, genel 866)
- 2026-11-30 01:50 belgesel tanıtım Short'ları durduruldu: 7 tanıtımın medyanı 87 (quiz Short medyanı 866); kota quiz Short'lara gidiyor
- 2026-11-30 02:10 belgesel tarzı Reels Short'ları geri geldi (format reels, ağırlık 2.0): abone/1000 1.20 vs kurgular 0.12
- 2026-11-30 GROWTH: yeni format mini (MİNİ BELGESEL) trial 1.2: belgesel anlatımı kurgularda abone getiriyor mu?
- 2026-12-02 05:15 format kaldırıldı: yalan (2026-12-02 05:15: medyan 103 (genel 777), takılma %60)
- 2026-12-02 17:17 format kaldırıldı: kart (2026-12-02 17:17: medyan 421 (genel 859), takılma %40)
- 2026-12-03 GROWTH: yeni format gercek (GERÇEK Mİ?) trial 1.2: 7 günlük medyan yerinde sayıyor (859→~900), iddia+oylama kancası yorum/abone getiriyor mu?
- 2026-12-10 GROWTH: yakindan kanca kadrajı düzeltildi (focus): kral akbaba Short'unun ilk 2,4 sn'si boş gökyüzüydü (17 izl.); yeni format yok (7 gün medyanı 899→930)
- 2026-12-14 GROWTH: yeni format yok (7 gün medyanı 934→1004, abone +15/7 gün); mini/top3 başlığında parantezli ad düzeltildi ('Pekan (fısher)' → 'Pekan'); belgesel: Türkiye/dünya dönüşüm kuralı
- 2026-12-17 GROWTH: yeni format yok (7 gün medyanı 903→1009, abone +19/7 gün); Pekan mini 3 izl. sebebi kanca karesinde hayvanın görünmemesi (kod değişmedi); belgesel: ilk canlı 30. saniyede kuralı (troNkjrFRkM ort. 52 sn izlendi)
- 2026-12-21 GROWTH: yeni format bilmece (BU HAYVAN KİM?) trial 1.2: 7 gün medyanı yerinde (haftalık 1007→1007), abone +19→+13/7 gün; quiz_short.shot_rects zoom>1 kadraj hatası düzeltildi (9:16 pencere ~2 kat dardı; Gri borazankuşu top3 230 izl. kancasında baş yoktu)
- 2026-12-24 GROWTH: yeni format fragman (BELGESEL FRAGMANI) trial 1.2: 7 gün medyanı artmadı (1015→1009), abone +13→+9/7 gün; docmini başlığında özel ad küçük harf hatası düzeltildi ('türkiye'de' → 'Türkiye'de'); belgesel: docmini anlatımında belgesel çağrısı kuralı
- 2026-12-28 GROWTH: yeni format hizli (HIZLI TUR) trial 1.2: 7 gün medyanı düştü (1.011→990), izlenme oranı %33-40'ta; döngü sonu + 0. karede anlatım + ad sonda; belgesel 4.0: kRLuEEkkwrU ve a0qvy2sh8rc başlık+kapak yenilendi
- 2026-12-31 GROWTH: yeni format uzaklas (UZAKLAŞIYORUZ) trial 1.2: 7 gün medyanı düştü (997→915), abone +12/7 gün (önceki tur +12); clue_items ortak yardımcı (hizli+uzaklas), jenerik ad sözcükleri (büyük/kuzey/doğu…) ipucu gizlemiyor; belgesel: başlıkta somut sahne kuralı

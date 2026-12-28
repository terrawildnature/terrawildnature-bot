# YouTube büyüme raporu — 2026-12-28 16:43 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **131**, toplam izlenme 219740, video 260
- Abone değişimi: son 1 gün 0, son 7 gün 12 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **998** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.36). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 33 | 859 | 19594 |
| 2026-11-30 | 29 | 932 | 24029 |
| 2026-12-07 | 34 | 1008 | 30143 |
| 2026-12-14 | 33 | 1007 | 32247 |
| 2026-12-21 | 28 | 982 | 25077 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 5 | 1031 | %0 | %39 | 0.40 | active |
| reels | 5 | 1007 | %0 | %32 | 0.19 | active |
| docmini | 3 | 999 | %0 | %43 | 0.33 | trial |
| bilmece | 6 | 999 | %0 | %34 | 0.62 | active |
| tahmin | 12 | 998 | %0 | %39 | 0.10 | active |
| mini | 15 | 997 | %7 | %33 | 0.65 | active |
| piksel | 4 | 976 | %0 | %37 | 0.26 | active |
| gercek | 4 | 972 | %0 | %33 | 0.00 | active |
| fragman | 3 | 959 | %0 | %32 | 0.00 | trial |
| top3 | 3 | 230 | %67 | %82 | 1.00 | active |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 16 | 12 | 1007 | %0 | %34 | 0.53 |  |
| 23 | 12 | 1005 | %8 | %36 | 0.38 |  |
| 13 | 12 | 1001 | %8 | %36 | 0.20 |  |
| 19 | 12 | 1001 | %0 | %35 | 0.42 |  |
| 11 | 12 | 956 | %8 | %36 | 0.21 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 60 | 998 | %5 | %35 | 0.36 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| sürüngen | 13 | 1007 | %0 | %36 | 0.22 |  |
| memeli | 21 | 1001 | %5 | %32 | 0.55 |  |
| balık | 1 | 999 | %0 | %81 | 0.00 |  |
| kuş | 21 | 988 | %5 | %36 | 0.27 |  |
| amfibi | 3 | 974 | %0 | %34 | 0.00 |  |
| böcek/örümcek | 1 | 108 | %100 |  |  |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| düz | 9 | 1003 | %0 | %35 | 0.25 |  |
| soru (?) | 26 | 1000 | %0 | %37 | 0.26 |  |
| ünlem (!) | 25 | 997 | %12 | %33 | 0.50 |  |

## Süre

| Süre | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 45+ sn | 10 | 1002 | %0 | %33 | 0.41 |  |
| 25-34 sn | 10 | 1000 | %20 | %40 | 0.14 |  |
| 35-44 sn | 40 | 997 | %2 | %35 | 0.38 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.5), top3 (active, ağırlık 0.31), piksel (active, ağırlık 0.66), yakindan (active, ağırlık 1.18), reels (active, ağırlık 0.56), mini (active, ağırlık 1.81), gercek (active, ağırlık 0.47), docmini (trial, ağırlık 1.2), bilmece (active, ağırlık 1.74), fragman (trial, ağırlık 1.2), hizli (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-12-18T20:14 top3 230 izl. — Gri Borazankuşu: 3 Süper Gücü Var! #shorts — **format top3 zayıf (medyan 230)**
- 2026-12-23T08:03 mini 108 izl. — İmparator Akrebi: Bu kara akrep mor ötesi ışıkta p — **başlık uzun**
- 2026-12-23T10:04 top3 50 izl. — Lekeli Su Samuru: 3 Süper Gücü Var! #shorts — **format top3 zayıf (medyan 230)**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1205 izl. — reels — 16:00 — sürüngen — Bacaksız Görünen Kertenkele: Sheltopusik #shorts
- 1050 izl. — mini — 16:00 — sürüngen — Bu kertenkelenin göz kapağı yok; gözünü yalıyor! #shorts
- 1035 izl. — yakindan — 13:00 — memeli — Bu Antilobun Dünyada 500'den Az Kaldı. Adını Biliyor musun? 
- 1034 izl. — yakindan — 23:00 — kuş — Bu Kuş Denizde Avlanıyor Ama Uçamıyor. Adını Biliyor musun? 
- 1033 izl. — mini — 19:00 — memeli — Bu fok nefesini 20 dakika tutup 550 m dalıyor! #shorts
- 1031 izl. — yakindan — 23:00 — sürüngen — Bu Rengarenk Yılanın Zehri Bir İnsanı Öldürebilir. Kim Bu? #
- 1030 izl. — yakindan — 16:00 — memeli — Bu Kemirgen Zehirli Kurbağayı Yiyor. Adını Biliyor musun? #s
- 1019 izl. — mini — 16:00 — memeli — Hayalet Yarasa: Adı vampir ama kuş avlayan dev yarasa! #shor

## Belgeseller

Son 7 günde tüm belgesellerin izlenmesi: **92** (önceki 7 gün 70).

Gösterim/TO: YouTube'un küçük resmi kaç kez gösterdiği ve tıklanma oranı (Reporting API, 1-2 gün gecikmeli). TO %3'ün altındaysa kapak/başlık zayıf; Ort. izlenen 4 dk'nın altındaysa içerik/açılış zayıf.

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Gösterim | TO | Abone | Başlık |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-02 | 56 | 995 | 0.0 | 30 | 4.2 dk (%14) | 14 | %7.14 | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 50 | 409 | 0.2 | 29 | 6.3 dk (%21) | 111 | %2.7 | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 46 | 122 | 0.0 | 30 |  | 62 | %3.23 |  | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 43 | 332 | 0.3 | 28 | 4.9 dk (%17) | 149 | %4.03 | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 39 | 135 | 0.0 | 29 |  | 78 | %0.0 |  | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 36 | 258 | 0.0 | 29 |  | 174 | %5.17 |  | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 32 | 169 | 0.5 | 31 |  | 670 | %1.94 |  | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 29 | 161 | 0.0 | 29 |  | 2582 | %1.63 |  | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 25 | 281 | 0.2 | 27 | 4.5 dk (%17) | 11991 | %1.07 | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 22 | 360 | 2.7 | 29 | 4.4 dk (%15) | 10149 | %1.32 | 1 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |
| 2026-12-09 | 18 | 18 | 0.0 | 30 |  | 818 | %0.61 |  | Dünyanın En Uzun Göçünü Yapan Hayvanlar [5C1vnaBjHs4] |
| 2026-12-12 | 15 | 93 | 0.2 | 11 |  | 702 | %2.85 |  | Dünyanın En Garip Görünümlü Hayvanları: Bunlar Gerçek mi? [troNkjrFRkM] |
| 2026-12-16 | 11 | 27 | 0.7 | 11 |  | 873 | %1.49 |  | Türkiye'de Karşılaşabileceğiniz En Tehlikeli 10 Hayvan [kRLuEEkkwrU] |
| 2026-12-19 | 8 | 8 | 1.0 | 11 |  | 279 | %0.72 |  | Isırığı En Güçlü Hayvanlar: İnsan Kaçıncı Sırada? [a0qvy2sh8rc] |
| 2026-12-23 | 4 | 43 | 10.8 | 11 |  | 1008 | %1.19 |  | Türkiye Denizlerinde Yaşayan En Tuhaf Canlılar [A3LpDw0LqrI] |
| 2026-12-26 | 1 | 14 | 14.0 | 11 |  | 94 | %0.0 |  | Dünyanın En Zeki Hayvanları: Bir Karga Telden Kanca Yaptı [5rQvpzDDlX4] |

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

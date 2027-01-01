# YouTube büyüme raporu — 2027-01-01 10:58 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **137**, toplam izlenme 239711, video 278
- Abone değişimi: son 1 gün 2, son 7 gün 12 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **992** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.35). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 2 | 869 | 1738 |
| 2026-11-23 | 33 | 859 | 20067 |
| 2026-11-30 | 27 | 932 | 22169 |
| 2026-12-07 | 33 | 1007 | 29259 |
| 2026-12-14 | 35 | 1007 | 34265 |
| 2026-12-21 | 33 | 993 | 30589 |
| 2026-12-28 | 10 | 950 | 9528 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 5 | 1030 | %0 | %39 | 0.39 | active |
| reels | 5 | 1002 | %0 | %34 | 0.41 | active |
| bilmece | 9 | 1001 | %0 | %30 | 0.68 | active |
| docmini | 3 | 999 | %0 | %33 | 0.66 | trial |
| tahmin | 7 | 998 | %0 | %37 | 0.00 | active |
| piksel | 4 | 992 | %0 | %34 | 0.25 | active |
| gercek | 4 | 988 | %0 | %33 | 0.00 | active |
| mini | 13 | 960 | %8 | %33 | 0.51 | active |
| fragman | 5 | 959 | %0 | %31 | 0.20 | active |
| hizli | 2 | 926 | %0 | %34 | 0.00 | trial |
| top3 | 3 | 230 | %67 | %43 | 0.00 | active |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 23 | 12 | 1008 | %8 | %33 | 0.45 |  |
| 16 | 12 | 1002 | %0 | %33 | 0.25 |  |
| 19 | 12 | 998 | %0 | %34 | 0.42 |  |
| 13 | 12 | 966 | %8 | %36 | 0.28 |  |
| 11 | 12 | 954 | %8 | %35 | 0.37 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 60 | 992 | %5 | %34 | 0.35 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| sürüngen | 11 | 1003 | %0 | %35 | 0.18 |  |
| balık | 1 | 999 | %0 | %80 | 0.00 |  |
| memeli | 19 | 997 | %5 | %31 | 0.45 |  |
| kuş | 24 | 988 | %4 | %33 | 0.35 |  |
| amfibi | 4 | 965 | %0 | %35 | 0.52 |  |
| böcek/örümcek | 1 | 108 | %100 |  |  |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| soru (?) | 26 | 998 | %0 | %34 | 0.31 |  |
| düz | 10 | 988 | %0 | %35 | 0.31 |  |
| ünlem (!) | 24 | 960 | %12 | %33 | 0.43 |  |

## Süre

| Süre | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 45+ sn | 16 | 999 | %0 | %32 | 0.39 |  |
| 35-44 sn | 36 | 990 | %3 | %33 | 0.40 |  |
| 25-34 sn | 8 | 977 | %25 | %40 | 0.00 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.51), top3 (active, ağırlık 0.31), piksel (active, ağırlık 0.65), yakindan (active, ağırlık 1.19), reels (active, ağırlık 1.19), mini (active, ağırlık 1.34), gercek (active, ağırlık 0.5), docmini (trial, ağırlık 1.2), bilmece (active, ağırlık 1.95), fragman (active, ağırlık 0.54), hizli (trial, ağırlık 1.2), uzaklas (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-12-18T20:14 top3 230 izl. — Gri Borazankuşu: 3 Süper Gücü Var! #shorts — **format top3 zayıf (medyan 230)**
- 2026-12-23T08:03 mini 108 izl. — İmparator Akrebi: Bu kara akrep mor ötesi ışıkta p — **başlık uzun**
- 2026-12-23T10:04 top3 50 izl. — Lekeli Su Samuru: 3 Süper Gücü Var! #shorts — **format top3 zayıf (medyan 230)**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1034 izl. — yakindan — 23:00 — kuş — Bu Kuş Denizde Avlanıyor Ama Uçamıyor. Adını Biliyor musun? 
- 1031 izl. — yakindan — 23:00 — sürüngen — Bu Rengarenk Yılanın Zehri Bir İnsanı Öldürebilir. Kim Bu? #
- 1030 izl. — yakindan — 16:00 — memeli — Bu Kemirgen Zehirli Kurbağayı Yiyor. Adını Biliyor musun? #s
- 1020 izl. — bilmece — 23:00 — memeli — Erkeği ve Dişisi Birbirine Hiç Benzemeyen Antilop #shorts
- 1018 izl. — docmini — 23:00 — kuş — Bu karga düz teli büküp kanca yaptı ilk denemede! #shorts
- 1015 izl. — mini — 16:00 — kuş — Boranda bu kuş reçine ve gübre yiyerek yaşıyor! #shorts
- 1012 izl. — piksel — 23:00 — memeli — Yünü Sadece Krallara Aitti: Bu Hayvanı Biliyor musun? #short
- 1009 izl. — tahmin — 19:00 — memeli — Bu Zırhlı Hayvanın Dört Yavrusu Hep Birbirinin Aynısı. Bildi

## Belgeseller

Son 7 günde tüm belgesellerin izlenmesi: **127** (önceki 7 gün 52).

Gösterim/TO: YouTube'un küçük resmi kaç kez gösterdiği ve tıklanma oranı (Reporting API, 1-2 gün gecikmeli). TO %3'ün altındaysa kapak/başlık zayıf; Ort. izlenen 4 dk'nın altındaysa içerik/açılış zayıf.

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Gösterim | TO | Abone | Başlık |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-02 | 59 | 995 | 0.0 | 30 | 4.2 dk (%14) | 19 | %5.26 | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 54 | 409 | 0.2 | 29 |  | 146 | %2.74 |  | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 50 | 122 | 0.0 | 30 |  | 78 | %2.56 |  | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 47 | 333 | 0.5 | 28 |  | 162 | %4.32 |  | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 43 | 135 | 0.0 | 29 |  | 104 | %0.0 |  | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 40 | 258 | 0.0 | 29 |  | 196 | %4.59 |  | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 36 | 170 | 0.2 | 31 |  | 709 | %1.97 |  | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 33 | 161 | 0.0 | 29 |  | 4444 | %1.73 |  | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 29 | 282 | 0.3 | 27 |  | 12005 | %1.07 |  | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 26 | 361 | 1.8 | 29 |  | 10229 | %1.37 |  | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |
| 2026-12-09 | 22 | 18 | 0.0 | 30 |  | 824 | %0.61 |  | Dünyanın En Uzun Göçünü Yapan Hayvanlar [5C1vnaBjHs4] |
| 2026-12-12 | 19 | 95 | 0.3 | 11 |  | 713 | %2.81 |  | Dünyanın En Garip Görünümlü Hayvanları: Bunlar Gerçek mi? [troNkjrFRkM] |
| 2026-12-16 | 15 | 28 | 0.5 | 11 |  | 899 | %1.67 |  | Türkiye'de Karşılaşabileceğiniz En Tehlikeli 10 Hayvan [kRLuEEkkwrU] |
| 2026-12-19 | 12 | 9 | 0.3 | 11 |  | 305 | %0.98 |  | Isırığı En Güçlü Hayvanlar: İnsan Kaçıncı Sırada? [a0qvy2sh8rc] |
| 2026-12-23 | 8 | 44 | 5.3 | 11 |  | 1703 | %1.47 |  | Türkiye Denizlerinde Yaşayan En Tuhaf Canlılar [A3LpDw0LqrI] |
| 2026-12-26 | 5 | 61 | 12.2 | 11 |  | 2371 | %1.39 |  | Dünyanın En Zeki Hayvanları: Bir Karga Telden Kanca Yaptı [5rQvpzDDlX4] |
| 2026-12-30 | 1 | 4 | 4.0 | 11 |  | 9 | %0.0 |  | Türkiye'nin En Renkli Hayvanları: Bunları Hiç Gördünüz mü? [Qx84TjSo2l8] |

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

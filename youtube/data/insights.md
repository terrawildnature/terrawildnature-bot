# YouTube büyüme raporu — 2026-12-17 12:46 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **114**, toplam izlenme 167379, video 200
- Abone değişimi: son 1 gün 3, son 7 gün 19 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **1000** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.51). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 32 | 798 | 19168 |
| 2026-11-30 | 29 | 932 | 24029 |
| 2026-12-07 | 33 | 1010 | 29104 |
| 2026-12-14 | 6 | 1000 | 5966 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| gercek | 12 | 1012 | %0 | %33 | 0.42 | active |
| yakindan | 8 | 1006 | %25 | %34 | 0.33 | active |
| reels | 6 | 1005 | %0 | %35 | 0.17 | active |
| mini | 13 | 1004 | %8 | %29 | 0.87 | active |
| tahmin | 5 | 1004 | %0 | %37 | 0.98 | active |
| docmini | 3 | 938 | %33 | %38 | 0.46 | trial |
| piksel | 7 | 937 | %14 | %36 | 0.33 | active |
| top3 | 4 | 834 | %25 | %44 | 0.34 | active |
| teaser | 2 | 109 | %100 | %22 | 0.00 |  |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 19 | 12 | 1014 | %0 | %35 | 0.42 |  |
| 13 | 11 | 1013 | %9 | %37 | 0.51 |  |
| 16 | 12 | 1004 | %8 | %35 | 0.82 |  |
| 23 | 11 | 1004 | %9 | %35 | 0.50 |  |
| 11 | 9 | 984 | %22 | %32 | 0.33 |  |
| 10 | 3 | 909 | %33 | %38 | 0.00 |  |
| 20 | 2 | 109 | %100 | %22 | 0.00 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 59 | 1000 | %12 | %35 | 0.51 |  |
| <60 dk | 1 | 115 | %100 | %25 | 0.00 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| böcek/örümcek | 1 | 1023 | %0 | %40 | 1.96 |  |
| balık | 1 | 1016 | %0 | %29 | 0.98 |  |
| sürüngen | 10 | 1014 | %20 | %36 | 0.24 |  |
| memeli | 24 | 1000 | %4 | %33 | 0.71 |  |
| kuş | 22 | 979 | %14 | %35 | 0.28 |  |
| ? | 2 | 109 | %100 | %22 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| soru (?) | 27 | 1001 | %11 | %35 | 0.52 |  |
| düz | 13 | 1000 | %15 | %35 | 0.18 |  |
| ünlem (!) | 20 | 995 | %15 | %34 | 0.72 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 1.94), top3 (active, ağırlık 0.31), piksel (active, ağırlık 0.57), yakindan (active, ağırlık 0.66), reels (active, ağırlık 0.51), mini (active, ağırlık 1.72), gercek (active, ağırlık 0.84), docmini (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-12-02T17:00 teaser 115 izl. — 38 Gramlık Bu Kuş Kilimanjaro'dan Yükseğe Uçuyor # — **bir önceki Short'tan 54 dk sonra yüklendi; başlık uzun**
- 2026-12-04T08:06 yakindan 117 izl. — Bu Gökkuşağı Renkli Kuş Asya'yı Aşıyor. Adını Bili — **başlık uzun**
- 2026-12-04T10:07 top3 180 izl. — Amboina Kaplumbağası: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**
- 2026-12-05T17:00 teaser 103 izl. — Bu Balık Somon Gibi Şelalelerden Sıçrıyor: İnci Ke — **başlık uzun**
- 2026-12-07T07:03 yakindan 17 izl. — Başı 5 Renkli Bu Dev Akbabanın Adını Biliyor musun — **başlık uzun**
- 2026-12-08T13:03 piksel 152 izl. — Bu Yılan Çıngıraklı Yılanları Yiyor. Adını Biliyor — **başlık uzun**
- 2026-12-09T20:04 docmini 222 izl. — 3 gramlık bu kuş 3.200 km uçuyor kışı geçirmek içi — **başlık uzun**
- 2026-12-13T08:07 mini 3 izl. — Pekan (fısher): Bu hayvan kirpiyi yüzünden ısırıp  — **başlık uzun**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1103 izl. — gercek — 13:00 — kuş — Bu Papağanın Kafası Akbabaya Benziyor. Gerçek mi? #shorts
- 1087 izl. — reels — 23:00 — sürüngen — 16 Bin Newton Isırık Kuvveti: Tuzlu Su Timsahı #shorts
- 1068 izl. — tahmin — 13:00 — kuş — Bu Küçük Kuş Dev Bir Apartman Yapıyor. Adını Biliyor musun? 
- 1064 izl. — mini — 16:00 — kuş — Dünyanın en büyük baykuşu 150'den az kaldı! #shorts
- 1056 izl. — tahmin — 13:00 — memeli — Bu Dev Aslanları Bile Püskürtüyor. Adını Biliyor musun? #sho
- 1041 izl. — gercek — 19:00 — memeli — Bu Antilop Diz Boyu Suda Koşarak Kaçıyor. Gerçek mi? #shorts
- 1038 izl. — yakindan — 13:00 — memeli — Bu Yırtıcı Afrika'nın En Yaygın Büyük Etoburu. Adını Biliyor
- 1034 izl. — yakindan — 16:00 — memeli — Bu Minik Hayvan Fillerle Akraba. Adını Biliyor musun? #short

## Belgeseller

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Abone | Başlık |
|---|---|---|---|---|---|---|---|
| 2026-11-02 | 44 | 995 | 0.0 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 39 | 408 | 0.0 | 29 | 6.3 dk (%21) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 35 | 122 | 0.0 | 30 | 4.7 dk (%15) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 32 | 330 | 1.3 | 28 | 4.9 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 28 | 135 | 0.2 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 25 | 258 | 0.3 | 29 | 5.0 dk (%17) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 21 | 164 | 1.0 | 31 | 5.0 dk (%16) | 1 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 18 | 161 | 0.2 | 29 | 4.1 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 14 | 279 | 0.3 | 27 | 4.5 dk (%17) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 11 | 340 | 3.7 | 29 | 4.0 dk (%14) | 1 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |
| 2026-12-09 | 7 | 17 | 2.3 | 30 | 4.5 dk (%15) | 0 | Dünyanın En Uzun Göçünü Yapan Hayvanlar [5C1vnaBjHs4] |
| 2026-12-12 | 4 | 92 | 23.0 | 11 | 0.9 dk (%8) | 0 | Dünyanın En Garip Görünümlü Hayvanları: Bunlar Gerçek mi? [troNkjrFRkM] |
| 2026-12-16 | 0 | 1 |  | 11 |  |  | Türkiye'nin En Tehlikeli 10 Hayvanı: Birincisi Çok Küçük [kRLuEEkkwrU] |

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

# YouTube büyüme raporu — 2026-12-16 12:42 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **111**, toplam izlenme 161483, video 194
- Abone değişimi: son 1 gün 2, son 7 gün 16 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **986** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.47). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 33 | 736 | 19329 |
| 2026-11-30 | 27 | 923 | 22039 |
| 2026-12-07 | 35 | 1007 | 30365 |
| 2026-12-14 | 1 | 931 | 931 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 7 | 1012 | %29 | %36 | 0.38 | active |
| gercek | 12 | 1012 | %0 | %34 | 0.45 | active |
| mini | 11 | 1004 | %9 | %33 | 0.83 | active |
| reels | 6 | 978 | %0 | %35 | 0.34 | active |
| tahmin | 6 | 970 | %0 | %40 | 0.71 | active |
| docmini | 3 | 938 | %33 | %38 | 0.46 | trial |
| piksel | 9 | 932 | %11 | %36 | 0.26 | active |
| top3 | 4 | 833 | %25 | %41 | 0.00 | active |
| teaser | 2 | 109 | %100 | %22 | 0.00 |  |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 19 | 11 | 1013 | %0 | %35 | 0.37 |  |
| 23 | 11 | 1010 | %9 | %36 | 0.50 |  |
| 16 | 12 | 1004 | %8 | %35 | 0.72 |  |
| 11 | 8 | 958 | %25 | %33 | 0.39 |  |
| 13 | 11 | 937 | %9 | %38 | 0.50 |  |
| 10 | 5 | 909 | %20 | %38 | 0.00 |  |
| 20 | 2 | 109 | %100 | %22 | 0.00 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 59 | 988 | %12 | %35 | 0.47 |  |
| <60 dk | 1 | 115 | %100 | %25 | 0.00 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| böcek/örümcek | 1 | 1023 | %0 | %40 | 1.96 |  |
| balık | 1 | 1016 | %0 | %29 | 0.98 |  |
| sürüngen | 12 | 1012 | %17 | %38 | 0.20 |  |
| kuş | 21 | 970 | %14 | %35 | 0.34 |  |
| memeli | 23 | 938 | %4 | %34 | 0.62 |  |
| ? | 2 | 109 | %100 | %22 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| ünlem (!) | 18 | 992 | %17 | %35 | 0.60 |  |
| soru (?) | 29 | 984 | %10 | %36 | 0.49 |  |
| düz | 13 | 946 | %15 | %35 | 0.27 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 1.45), top3 (active, ağırlık 0.31), piksel (active, ağırlık 0.49), yakindan (active, ağırlık 0.84), reels (active, ağırlık 0.7), mini (active, ağırlık 1.82), gercek (active, ağırlık 1.01), docmini (trial, ağırlık 1.2)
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
| 2026-11-02 | 43 | 995 | 0.0 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 38 | 408 | 0.0 | 29 | 6.3 dk (%21) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 34 | 122 | 0.0 | 30 | 4.7 dk (%15) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 31 | 330 | 1.5 | 28 | 4.9 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 27 | 135 | 0.2 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 24 | 258 | 0.8 | 29 | 5.0 dk (%17) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 20 | 161 | 0.7 | 31 | 4.5 dk (%14) | 1 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 17 | 161 | 0.2 | 29 | 4.1 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 13 | 278 | 0.2 | 27 | 4.5 dk (%17) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 10 | 334 | 3.2 | 29 | 4.0 dk (%14) | 1 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |
| 2026-12-09 | 6 | 17 | 2.8 | 30 | 4.5 dk (%15) | 0 | Dünyanın En Uzun Göçünü Yapan Hayvanlar [5C1vnaBjHs4] |
| 2026-12-12 | 3 | 92 | 30.7 | 11 | 1.1 dk (%10) | 0 | Dünyanın En Garip Görünümlü Hayvanları: Bunlar Gerçek mi? [troNkjrFRkM] |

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

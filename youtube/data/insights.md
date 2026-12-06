# YouTube büyüme raporu — 2026-12-06 18:04 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **90**, toplam izlenme 116222, video 144
- Abone değişimi: son 1 gün 0, son 7 gün None (None = henüz yeterli ölçüm yok)

Son 57 puanlanmış Short'un 48 saat medyanı: **892** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.39). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 33 | 736 | 19329 |
| 2026-11-30 | 20 | 917 | 16149 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 6 | 1016 | %33 | %38 | 0.31 | active |
| mini | 3 | 1011 | %0 | %28 | 1.04 | trial |
| gercek | 2 | 973 | %0 | %36 | 1.57 | trial |
| tahmin | 8 | 928 | %0 | %43 | 0.14 | active |
| piksel | 8 | 910 | %12 | %38 | 0.32 | active |
| reels | 4 | 902 | %0 | %29 | 0.28 | active |
| top3 | 8 | 786 | %25 | %40 | 0.20 | active |
| kart | 5 | 421 | %40 | %34 | 0.00 | retired |
| yalan | 5 | 103 | %60 | %25 | 0.49 | retired |
| teaser | 3 | 56 | %100 | %19 | 0.00 |  |
| ipucu | 5 | 47 | %80 | %49 | 1.11 | retired |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 16 | 4 | 1010 | %0 | %39 | 0.68 |  |
| 4 | 1 | 985 | %0 | %69 | 0.00 |  |
| 18 | 3 | 977 | %33 | %42 | 0.00 |  |
| 2 | 1 | 920 | %0 | %37 | 0.00 |  |
| 10 | 2 | 916 | %0 | %33 | 0.00 |  |
| 19 | 3 | 911 | %0 | %34 | 0.47 |  |
| 23 | 5 | 910 | %20 | %35 | 1.11 |  |
| 15 | 2 | 869 | %0 | %43 | 0.00 |  |
| 13 | 4 | 866 | %25 | %41 | 0.00 |  |
| 1 | 5 | 859 | %20 | %40 | 0.60 |  |
| 21 | 6 | 811 | %33 | %43 | 0.26 |  |
| 22 | 4 | 703 | %25 | %45 | 0.38 |  |
| 11 | 2 | 520 | %50 | %32 | 1.14 |  |
| 0 | 3 | 235 | %67 | %39 | 0.93 |  |
| 20 | 12 | 144 | %58 | %31 | 0.20 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 44 | 899 | %27 | %39 | 0.45 |  |
| <60 dk | 13 | 421 | %38 | %36 | 0.14 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| böcek/örümcek | 1 | 1023 | %0 | %40 | 1.95 |  |
| sürüngen | 9 | 935 | %11 | %44 | 0.26 |  |
| memeli | 27 | 909 | %19 | %35 | 0.36 |  |
| kuş | 8 | 790 | %25 | %38 | 0.62 |  |
| deniz omurgasızı | 9 | 116 | %67 | %43 | 0.00 |  |
| ? | 3 | 56 | %100 | %19 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| soru (?) | 31 | 899 | %29 | %40 | 0.41 |  |
| ünlem (!) | 11 | 899 | %18 | %39 | 0.51 |  |
| düz | 15 | 797 | %40 | %29 | 0.25 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.54), top3 (active, ağırlık 0.39), piksel (active, ağırlık 0.86), yakindan (active, ağırlık 1.02), reels (active, ağırlık 2.0), mini (trial, ağırlık 1.2), gercek (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-11-24T18:22 ipucu 41 izl. — Memeli Ama Yumurtluyor! Bu Hayvanı Tanıyor musun?  — **format ipucu zayıf (medyan 47); başlık uzun**
- 2026-11-24T20:38 yakindan 109 izl. — Bu Masmavi Canlı 30 cm'ye Kadar Büyüyor! Adı Ne? # — **grup deniz omurgasızı zayıf (medyan 116); başlık uzun**
- 2026-11-25T17:00 teaser 52 izl. — Gözleri Beyni Kadar Büyük Olan Küçük Primat: Tarsi — **format teaser zayıf (medyan 56); saat 20 zayıf (medyan 144); grup ? zayıf (medyan 56); başlık uzun**
- 2026-11-25T17:41 yalan 83 izl. — Velella Hakkında 3 Bilgi: Hangisi Yalan? #shorts — **format yalan zayıf (medyan 103); saat 20 zayıf (medyan 144); grup deniz omurgasızı zayıf (medyan 116); bir önceki Short'tan 41 dk sonra yüklendi**
- 2026-11-25T17:44 tahmin 315 izl. — 10 cm'lik Kırmızı Kalemleri Var! Bu Canlı Ne? #sho — **saat 20 zayıf (medyan 144); grup deniz omurgasızı zayıf (medyan 116); bir önceki Short'tan 3 dk sonra yüklendi**
- 2026-11-25T17:57 ipucu 5 izl. — Bu Küçük Antilop Kayalarda Eşiyle Düet Yapıyor #sh — **format ipucu zayıf (medyan 47); saat 20 zayıf (medyan 144); bir önceki Short'tan 13 dk sonra yüklendi**
- 2026-11-26T17:43 yalan 101 izl. — Kırmızı Muntjak Hakkında 3 Bilgi: Hangisi Yalan? # — **format yalan zayıf (medyan 103); saat 20 zayıf (medyan 144); bir önceki Short'tan 18 dk sonra yüklendi; başlık uzun**
- 2026-11-26T22:31 ipucu 47 izl. — Bu Karides Dans Ederek Müşteri Çağırıyor. Adı Ne?  — **format ipucu zayıf (medyan 47); grup deniz omurgasızı zayıf (medyan 116); başlık uzun**
- 2026-11-27T19:27 kart 240 izl. — Hayvan Kartı: Sunda Kolugosu #shorts — **format kart zayıf (medyan 421)**
- 2026-11-28T17:00 teaser 56 izl. — Bacakları Zebra Gibi Ama Zürafanın Akrabası: Okapi — **format teaser zayıf (medyan 56); saat 20 zayıf (medyan 144); grup ? zayıf (medyan 56); başlık uzun**
- 2026-11-29T21:30 kart 235 izl. — Hayvan Kartı: Gökkuşağı Arıkuşu #shorts — **format kart zayıf (medyan 421); saat 0 zayıf (medyan 235)**
- 2026-11-29T21:34 yalan 103 izl. — Kaya Hiraksı Hakkında 3 Bilgi: Hangisi Yalan? #sho — **format yalan zayıf (medyan 103); saat 0 zayıf (medyan 235); bir önceki Short'tan 4 dk sonra yüklendi**
- 2026-12-02T17:00 teaser 115 izl. — 38 Gramlık Bu Kuş Kilimanjaro'dan Yükseğe Uçuyor # — **format teaser zayıf (medyan 56); saat 20 zayıf (medyan 144); grup ? zayıf (medyan 56); bir önceki Short'tan 54 dk sonra yüklendi; başlık uzun**
- 2026-12-04T08:06 yakindan 117 izl. — Bu Gökkuşağı Renkli Kuş Asya'yı Aşıyor. Adını Bili — **başlık uzun**
- 2026-12-04T10:07 top3 180 izl. — Amboina Kaplumbağası: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1067 izl. — yakindan — 20:00 — memeli — Bu Zebra Yabani Atların En Büyüğü. Adını Biliyor musun? #sho
- 1057 izl. — yakindan — 21:00 — memeli — 600 Metreye Dalıp 1 Saat Kalıyor! Bu Hayvan Ne? #shorts
- 1034 izl. — yakindan — 16:00 — memeli — Bu Minik Hayvan Fillerle Akraba. Adını Biliyor musun? #short
- 1023 izl. — mini — 23:00 — kuş — Bu kuş karnında 25 ml su taşıyor yavruları için! #shorts
- 1023 izl. — gercek — 16:00 — böcek/örümcek — Bu Kelebeğin Mavi Rengi Boya Değil. Gerçek mi? #shorts
- 1019 izl. — piksel — 20:00 — memeli — Bu Hayvan Pembe Salgı Çıkarıyor. Adını Biliyor musun? #short
- 1011 izl. — mini — 23:00 — memeli — Bu maymun yolunun %70'inden fazlasını sıçrayarak gider! #sho
- 1006 izl. — top3 — 20:00 — sürüngen — Gergedan İguanası: 3 Süper Gücü Var! #shorts

## Belgeseller

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Abone | Başlık |
|---|---|---|---|---|---|---|---|
| 2026-11-02 | 34 | 995 | 0.3 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 28 | 407 | 1.5 | 29 | 6.4 dk (%22) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 24 | 122 | 1.2 | 30 | 4.7 dk (%15) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 21 | 319 | 0.8 | 28 | 4.8 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 17 | 134 | 0.2 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 14 | 245 | 1.7 | 29 | 5.4 dk (%18) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 10 | 154 | 0.8 | 31 | 3.9 dk (%13) | 0 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 7 | 160 | 14.7 | 29 | 4.0 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 3 | 277 | 92.0 | 27 | 4.8 dk (%18) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 0 | 146 |  | 29 | 0.3 dk (%1) | 0 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |

## Geçmiş kararlar

- 2026-11-30 01:44 grup Short'a çevrilmiyor: deniz omurgasızı (medyan 144, genel 866)
- 2026-11-30 01:50 belgesel tanıtım Short'ları durduruldu: 7 tanıtımın medyanı 87 (quiz Short medyanı 866); kota quiz Short'lara gidiyor
- 2026-11-30 02:10 belgesel tarzı Reels Short'ları geri geldi (format reels, ağırlık 2.0): abone/1000 1.20 vs kurgular 0.12
- 2026-11-30 GROWTH: yeni format mini (MİNİ BELGESEL) trial 1.2: belgesel anlatımı kurgularda abone getiriyor mu?
- 2026-12-02 05:15 format kaldırıldı: yalan (2026-12-02 05:15: medyan 103 (genel 777), takılma %60)
- 2026-12-02 17:17 format kaldırıldı: kart (2026-12-02 17:17: medyan 421 (genel 859), takılma %40)
- 2026-12-03 GROWTH: yeni format gercek (GERÇEK Mİ?) trial 1.2: 7 günlük medyan yerinde sayıyor (859→~900), iddia+oylama kancası yorum/abone getiriyor mu?

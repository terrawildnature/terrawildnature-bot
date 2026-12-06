# YouTube büyüme raporu — 2026-12-06 06:02 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **90**, toplam izlenme 114632, video 141
- Abone değişimi: son 1 gün 0, son 7 gün None (None = henüz yeterli ölçüm yok)

Son 54 puanlanmış Short'un 48 saat medyanı: **899** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.38). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 33 | 874 | 20842 |
| 2026-11-30 | 17 | 923 | 14818 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 5 | 1012 | %20 | %38 | 0.24 | active |
| mini | 3 | 1011 | %0 | %28 | 1.04 | trial |
| gercek | 2 | 973 | %0 | %36 | 1.57 | trial |
| tahmin | 7 | 935 | %0 | %43 | 0.15 | active |
| piksel | 9 | 909 | %11 | %38 | 0.28 | active |
| reels | 4 | 902 | %0 | %29 | 0.28 | active |
| top3 | 7 | 886 | %14 | %40 | 0.20 | active |
| yalan | 4 | 481 | %50 | %27 | 0.51 | retired |
| kart | 5 | 421 | %40 | %34 | 0.00 | retired |
| teaser | 3 | 56 | %100 | %19 | 0.00 |  |
| ipucu | 5 | 47 | %80 | %49 | 1.11 | retired |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 16 | 3 | 997 | %0 | %39 | 0.68 |  |
| 4 | 1 | 985 | %0 | %69 | 0.00 |  |
| 18 | 3 | 977 | %33 | %42 | 0.00 |  |
| 13 | 3 | 935 | %0 | %41 | 0.00 |  |
| 11 | 1 | 923 | %0 | %32 | 1.14 |  |
| 2 | 1 | 920 | %0 | %37 | 0.00 |  |
| 10 | 2 | 916 | %0 | %33 | 0.00 |  |
| 19 | 3 | 911 | %0 | %34 | 0.47 |  |
| 23 | 5 | 910 | %20 | %35 | 1.11 |  |
| 15 | 2 | 869 | %0 | %43 | 0.00 |  |
| 1 | 6 | 866 | %17 | %39 | 0.47 |  |
| 21 | 6 | 811 | %33 | %43 | 0.26 |  |
| 22 | 4 | 703 | %25 | %45 | 0.38 |  |
| 0 | 3 | 235 | %67 | %39 | 0.93 |  |
| 20 | 11 | 173 | %55 | %34 | 0.18 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 42 | 899 | %24 | %39 | 0.44 |  |
| <60 dk | 12 | 852 | %33 | %35 | 0.13 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| böcek/örümcek | 1 | 1023 | %0 | %40 | 1.95 |  |
| sürüngen | 8 | 960 | %0 | %44 | 0.26 |  |
| kuş | 8 | 928 | %12 | %36 | 0.51 |  |
| memeli | 26 | 906 | %19 | %35 | 0.36 |  |
| deniz omurgasızı | 8 | 144 | %62 | %48 | 0.00 |  |
| ? | 3 | 56 | %100 | %19 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| ünlem (!) | 10 | 942 | %10 | %39 | 0.51 |  |
| soru (?) | 27 | 909 | %26 | %40 | 0.42 |  |
| düz | 17 | 892 | %35 | %29 | 0.20 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.54), top3 (active, ağırlık 0.51), piksel (active, ağırlık 0.77), yakindan (active, ağırlık 0.79), reels (active, ağırlık 2.0), mini (trial, ağırlık 1.2), gercek (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-11-22T15:14 ipucu 49 izl. — Kolları 30 Metreye Uzanıyor! Bu Canlıyı Tanıyor mu — **format ipucu zayıf (medyan 47); grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-22T17:47 top3 173 izl. — Nomura Denizanası: 3 Süper Gücü Var! #shorts — **saat 20 zayıf (medyan 173); grup deniz omurgasızı zayıf (medyan 144)**
- 2026-11-23T18:47 piksel 116 izl. — 5 cm'lik Bu Karides Deniz Yıldızını Deviriyor! Adı — **grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-23T19:12 kart 421 izl. — Hayvan Kartı: Beyaz Elli Jibon #shorts — **format kart zayıf (medyan 421); bir önceki Short'tan 21 dk sonra yüklendi**
- 2026-11-24T18:22 ipucu 41 izl. — Memeli Ama Yumurtluyor! Bu Hayvanı Tanıyor musun?  — **format ipucu zayıf (medyan 47); başlık uzun**
- 2026-11-24T20:38 yakindan 109 izl. — Bu Masmavi Canlı 30 cm'ye Kadar Büyüyor! Adı Ne? # — **grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-25T17:00 teaser 52 izl. — Gözleri Beyni Kadar Büyük Olan Küçük Primat: Tarsi — **format teaser zayıf (medyan 56); saat 20 zayıf (medyan 173); grup ? zayıf (medyan 56); başlık uzun**
- 2026-11-25T17:57 ipucu 5 izl. — Bu Küçük Antilop Kayalarda Eşiyle Düet Yapıyor #sh — **format ipucu zayıf (medyan 47); saat 20 zayıf (medyan 173); bir önceki Short'tan 57 dk sonra yüklendi**
- 2026-11-26T17:43 yalan 101 izl. — Kırmızı Muntjak Hakkında 3 Bilgi: Hangisi Yalan? # — **format yalan zayıf (medyan 481); saat 20 zayıf (medyan 173); bir önceki Short'tan 18 dk sonra yüklendi; başlık uzun**
- 2026-11-26T22:31 ipucu 47 izl. — Bu Karides Dans Ederek Müşteri Çağırıyor. Adı Ne?  — **format ipucu zayıf (medyan 47); grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-27T19:27 kart 240 izl. — Hayvan Kartı: Sunda Kolugosu #shorts — **format kart zayıf (medyan 421)**
- 2026-11-28T17:00 teaser 56 izl. — Bacakları Zebra Gibi Ama Zürafanın Akrabası: Okapi — **format teaser zayıf (medyan 56); saat 20 zayıf (medyan 173); grup ? zayıf (medyan 56); başlık uzun**
- 2026-11-29T21:30 kart 235 izl. — Hayvan Kartı: Gökkuşağı Arıkuşu #shorts — **format kart zayıf (medyan 421); saat 0 zayıf (medyan 235)**
- 2026-11-29T21:34 yalan 103 izl. — Kaya Hiraksı Hakkında 3 Bilgi: Hangisi Yalan? #sho — **format yalan zayıf (medyan 481); saat 0 zayıf (medyan 235); bir önceki Short'tan 4 dk sonra yüklendi**
- 2026-12-02T17:00 teaser 115 izl. — 38 Gramlık Bu Kuş Kilimanjaro'dan Yükseğe Uçuyor # — **format teaser zayıf (medyan 56); saat 20 zayıf (medyan 173); grup ? zayıf (medyan 56); bir önceki Short'tan 54 dk sonra yüklendi; başlık uzun**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1067 izl. — yakindan — 20:00 — memeli — Bu Zebra Yabani Atların En Büyüğü. Adını Biliyor musun? #sho
- 1057 izl. — yakindan — 21:00 — memeli — 600 Metreye Dalıp 1 Saat Kalıyor! Bu Hayvan Ne? #shorts
- 1023 izl. — mini — 23:00 — kuş — Bu kuş karnında 25 ml su taşıyor yavruları için! #shorts
- 1023 izl. — gercek — 16:00 — böcek/örümcek — Bu Kelebeğin Mavi Rengi Boya Değil. Gerçek mi? #shorts
- 1019 izl. — piksel — 20:00 — memeli — Bu Hayvan Pembe Salgı Çıkarıyor. Adını Biliyor musun? #short
- 1012 izl. — yakindan — 20:00 — kuş — Bu Güvercinin Başında Dantel Gibi Bir Taç Var #shorts
- 1011 izl. — mini — 23:00 — memeli — Bu maymun yolunun %70'inden fazlasını sıçrayarak gider! #sho
- 1006 izl. — top3 — 20:00 — sürüngen — Gergedan İguanası: 3 Süper Gücü Var! #shorts

## Belgeseller

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Abone | Başlık |
|---|---|---|---|---|---|---|---|
| 2026-11-02 | 33 | 995 | 0.3 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 28 | 406 | 1.3 | 29 | 6.4 dk (%22) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 24 | 122 | 1.2 | 30 | 4.7 dk (%15) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 21 | 319 | 0.8 | 28 | 4.8 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 17 | 134 | 0.2 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 14 | 245 | 1.7 | 29 | 5.4 dk (%18) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 10 | 156 | 1.2 | 31 | 3.9 dk (%13) | 0 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 7 | 160 | 14.7 | 29 | 4.0 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 3 | 267 | 88.7 | 27 | 4.8 dk (%18) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 0 | 67 |  | 29 | 0.3 dk (%1) | 0 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |

## Geçmiş kararlar

- 2026-11-30 01:44 grup Short'a çevrilmiyor: deniz omurgasızı (medyan 144, genel 866)
- 2026-11-30 01:50 belgesel tanıtım Short'ları durduruldu: 7 tanıtımın medyanı 87 (quiz Short medyanı 866); kota quiz Short'lara gidiyor
- 2026-11-30 02:10 belgesel tarzı Reels Short'ları geri geldi (format reels, ağırlık 2.0): abone/1000 1.20 vs kurgular 0.12
- 2026-11-30 GROWTH: yeni format mini (MİNİ BELGESEL) trial 1.2: belgesel anlatımı kurgularda abone getiriyor mu?
- 2026-12-02 05:15 format kaldırıldı: yalan (2026-12-02 05:15: medyan 103 (genel 777), takılma %60)
- 2026-12-02 17:17 format kaldırıldı: kart (2026-12-02 17:17: medyan 421 (genel 859), takılma %40)
- 2026-12-03 GROWTH: yeni format gercek (GERÇEK Mİ?) trial 1.2: 7 günlük medyan yerinde sayıyor (859→~900), iddia+oylama kancası yorum/abone getiriyor mu?

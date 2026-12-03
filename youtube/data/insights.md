# YouTube büyüme raporu — 2026-12-03 17:22 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **84**, toplam izlenme 104549, video 131
- Abone değişimi: son 1 gün 0, son 7 gün None (None = henüz yeterli ölçüm yok)

Son 39 puanlanmış Short'un 48 saat medyanı: **874** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.24). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 31 | 874 | 18934 |
| 2026-11-30 | 4 | 896 | 3585 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 5 | 1012 | %20 | %38 | 0.00 | active |
| top3 | 6 | 936 | %17 | %47 | 0.27 | active |
| tahmin | 6 | 910 | %0 | %42 | 0.20 | active |
| piksel | 5 | 899 | %20 | %38 | 0.55 | active |
| mini | 1 | 899 | %0 |  |  | trial |
| reels | 2 | 844 | %0 | %37 | 0.00 | active |
| kart | 4 | 571 | %50 | %35 | 0.00 | retired |
| yalan | 4 | 102 | %75 | %23 | 0.00 | retired |
| teaser | 2 | 54 | %100 | %12 | 0.00 |  |
| ipucu | 4 | 48 | %75 | %56 | 1.19 | retired |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 16 | 1 | 997 | %0 |  |  |  |
| 22 | 3 | 985 | %33 | %60 | 0.45 |  |
| 18 | 3 | 977 | %33 | %42 | 0.00 |  |
| 2 | 1 | 920 | %0 | %37 | 0.00 |  |
| 10 | 1 | 899 | %0 |  |  |  |
| 21 | 5 | 886 | %20 | %40 | 0.27 |  |
| 1 | 5 | 874 | %20 | %38 | 0.59 |  |
| 15 | 2 | 869 | %0 | %43 | 0.00 |  |
| 13 | 1 | 797 | %0 |  |  |  |
| 23 | 2 | 500 | %50 | %37 | 0.00 |  |
| 20 | 12 | 244 | %50 | %34 | 0.00 |  |
| 0 | 3 | 235 | %67 | %38 | 1.01 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 28 | 880 | %32 | %38 | 0.34 |  |
| <60 dk | 11 | 818 | %36 | %37 | 0.00 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| sürüngen | 7 | 985 | %0 | %47 | 0.44 |  |
| memeli | 16 | 897 | %25 | %37 | 0.10 |  |
| kuş | 4 | 823 | %25 | %38 | 0.70 |  |
| deniz omurgasızı | 10 | 144 | %60 | %41 | 0.00 |  |
| ? | 2 | 54 | %100 | %12 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| ünlem (!) | 7 | 899 | %14 | %47 | 0.27 |  |
| soru (?) | 21 | 818 | %33 | %39 | 0.31 |  |
| düz | 11 | 797 | %45 | %34 | 0.00 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.92), top3 (active, ağırlık 1.29), piksel (active, ağırlık 2.12), yakindan (active, ağırlık 0.67), reels (active, ağırlık 2.0), mini (trial, ağırlık 1.2), gercek (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-11-22T15:14 ipucu 49 izl. — Kolları 30 Metreye Uzanıyor! Bu Canlıyı Tanıyor mu — **format ipucu zayıf (medyan 48); grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-22T17:47 top3 173 izl. — Nomura Denizanası: 3 Süper Gücü Var! #shorts — **saat 20 zayıf (medyan 244); grup deniz omurgasızı zayıf (medyan 144)**
- 2026-11-23T18:47 piksel 116 izl. — 5 cm'lik Bu Karides Deniz Yıldızını Deviriyor! Adı — **grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-24T20:38 yakindan 109 izl. — Bu Masmavi Canlı 30 cm'ye Kadar Büyüyor! Adı Ne? # — **grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-25T17:00 teaser 52 izl. — Gözleri Beyni Kadar Büyük Olan Küçük Primat: Tarsi — **saat 20 zayıf (medyan 244); başlık uzun**
- 2026-11-25T17:41 yalan 83 izl. — Velella Hakkında 3 Bilgi: Hangisi Yalan? #shorts — **format yalan zayıf (medyan 102); saat 20 zayıf (medyan 244); grup deniz omurgasızı zayıf (medyan 144); bir önceki Short'tan 41 dk sonra yüklendi**
- 2026-11-25T17:44 tahmin 315 izl. — 10 cm'lik Kırmızı Kalemleri Var! Bu Canlı Ne? #sho — **saat 20 zayıf (medyan 244); grup deniz omurgasızı zayıf (medyan 144); bir önceki Short'tan 3 dk sonra yüklendi**
- 2026-11-25T17:57 ipucu 5 izl. — Bu Küçük Antilop Kayalarda Eşiyle Düet Yapıyor #sh — **format ipucu zayıf (medyan 48); saat 20 zayıf (medyan 244); bir önceki Short'tan 13 dk sonra yüklendi**
- 2026-11-26T17:43 yalan 101 izl. — Kırmızı Muntjak Hakkında 3 Bilgi: Hangisi Yalan? # — **format yalan zayıf (medyan 102); saat 20 zayıf (medyan 244); bir önceki Short'tan 18 dk sonra yüklendi; başlık uzun**
- 2026-11-26T22:31 ipucu 47 izl. — Bu Karides Dans Ederek Müşteri Çağırıyor. Adı Ne?  — **format ipucu zayıf (medyan 48); grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-27T19:27 kart 240 izl. — Hayvan Kartı: Sunda Kolugosu #shorts — **format kart zayıf (medyan 571)**
- 2026-11-28T17:00 teaser 56 izl. — Bacakları Zebra Gibi Ama Zürafanın Akrabası: Okapi — **saat 20 zayıf (medyan 244); başlık uzun**
- 2026-11-29T21:30 kart 235 izl. — Hayvan Kartı: Gökkuşağı Arıkuşu #shorts — **format kart zayıf (medyan 571); saat 0 zayıf (medyan 235)**
- 2026-11-29T21:34 yalan 103 izl. — Kaya Hiraksı Hakkında 3 Bilgi: Hangisi Yalan? #sho — **format yalan zayıf (medyan 102); saat 0 zayıf (medyan 235); bir önceki Short'tan 4 dk sonra yüklendi**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1067 izl. — yakindan — 20:00 — memeli — Bu Zebra Yabani Atların En Büyüğü. Adını Biliyor musun? #sho
- 1057 izl. — yakindan — 21:00 — memeli — 600 Metreye Dalıp 1 Saat Kalıyor! Bu Hayvan Ne? #shorts
- 1019 izl. — piksel — 20:00 — memeli — Bu Hayvan Pembe Salgı Çıkarıyor. Adını Biliyor musun? #short
- 1012 izl. — yakindan — 20:00 — kuş — Bu Güvercinin Başında Dantel Gibi Bir Taç Var #shorts
- 1006 izl. — top3 — 20:00 — sürüngen — Gergedan İguanası: 3 Süper Gücü Var! #shorts
- 999 izl. — yakindan — 18:00 — kuş — Bu Kuş Gündüz Ağaç Kütüğüne Dönüşüyor. Adı Ne? #shorts
- 997 izl. — top3 — 16:00 — sürüngen — Yumurta Yiyen Yılan: 3 Süper Gücü Var! #shorts
- 991 izl. — tahmin — 22:00 — sürüngen — Bu Deniz Yılanı Evine Geri Dönmeyi Biliyor. Adı Ne? #shorts

## Belgeseller

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Abone | Başlık |
|---|---|---|---|---|---|---|---|
| 2026-11-02 | 31 | 994 | 0.3 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 25 | 404 | 2.0 | 29 | 6.4 dk (%22) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 21 | 122 | 2.3 | 30 | 4.8 dk (%16) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 18 | 319 | 1.7 | 28 | 4.8 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 14 | 134 | 0.3 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 11 | 237 | 0.7 | 29 | 5.5 dk (%18) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 7 | 152 | 1.0 | 31 | 4.0 dk (%13) | 0 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 4 | 159 | 29.0 | 29 | 4.3 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 0 | 43 |  | 27 | 0.0 dk (%0) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |

## Geçmiş kararlar

- 2026-11-30 01:44 grup Short'a çevrilmiyor: deniz omurgasızı (medyan 144, genel 866)
- 2026-11-30 01:50 belgesel tanıtım Short'ları durduruldu: 7 tanıtımın medyanı 87 (quiz Short medyanı 866); kota quiz Short'lara gidiyor
- 2026-11-30 02:10 belgesel tarzı Reels Short'ları geri geldi (format reels, ağırlık 2.0): abone/1000 1.20 vs kurgular 0.12
- 2026-11-30 GROWTH: yeni format mini (MİNİ BELGESEL) trial 1.2: belgesel anlatımı kurgularda abone getiriyor mu?
- 2026-12-02 05:15 format kaldırıldı: yalan (2026-12-02 05:15: medyan 103 (genel 777), takılma %60)
- 2026-12-02 17:17 format kaldırıldı: kart (2026-12-02 17:17: medyan 421 (genel 859), takılma %40)
- 2026-12-03 GROWTH: yeni format gercek (GERÇEK Mİ?) trial 1.2: 7 günlük medyan yerinde sayıyor (859→~900), iddia+oylama kancası yorum/abone getiriyor mu?

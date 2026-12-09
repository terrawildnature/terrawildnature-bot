# YouTube büyüme raporu — 2026-12-09 06:14 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **95**, toplam izlenme 123911, video 156
- Abone değişimi: son 1 gün 0, son 7 gün 12 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **900** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.39). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 34 | 798 | 20263 |
| 2026-11-30 | 29 | 932 | 24029 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| gercek | 3 | 1016 | %0 | %36 | 1.00 | trial |
| yakindan | 7 | 999 | %29 | %36 | 0.37 | active |
| mini | 5 | 990 | %0 | %28 | 0.82 | active |
| docmini | 1 | 938 | %0 | %38 | 0.00 | trial |
| tahmin | 5 | 935 | %0 | %47 | 0.24 | active |
| reels | 7 | 911 | %0 | %29 | 0.30 | active |
| piksel | 8 | 910 | %0 | %37 | 0.28 | active |
| top3 | 7 | 886 | %14 | %39 | 0.18 | active |
| kart | 4 | 571 | %50 | %35 | 0.00 | retired |
| yalan | 5 | 103 | %60 | %25 | 0.49 | retired |
| teaser | 4 | 80 | %100 | %20 | 0.00 |  |
| ipucu | 4 | 44 | %75 | %47 | 1.17 | retired |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 18 | 1 | 999 | %0 | %38 | 0.00 |  |
| 16 | 5 | 997 | %0 | %36 | 0.61 |  |
| 23 | 7 | 990 | %14 | %35 | 0.82 |  |
| 4 | 1 | 985 | %0 | %69 | 0.00 |  |
| 22 | 3 | 985 | %33 | %60 | 0.45 |  |
| 19 | 5 | 946 | %0 | %35 | 0.21 |  |
| 10 | 3 | 932 | %0 | %38 | 0.00 |  |
| 11 | 3 | 923 | %33 | %33 | 0.49 |  |
| 2 | 1 | 920 | %0 | %37 | 0.00 |  |
| 13 | 5 | 903 | %20 | %33 | 0.26 |  |
| 1 | 6 | 866 | %17 | %39 | 0.47 |  |
| 21 | 4 | 811 | %25 | %42 | 0.38 |  |
| 0 | 3 | 235 | %67 | %39 | 0.93 |  |
| 20 | 13 | 115 | %54 | %29 | 0.17 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 49 | 910 | %20 | %36 | 0.42 |  |
| <60 dk | 11 | 315 | %45 | %34 | 0.18 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| böcek/örümcek | 1 | 1023 | %0 | %40 | 1.96 |  |
| sürüngen | 11 | 985 | %9 | %39 | 0.20 |  |
| kuş | 9 | 910 | %22 | %36 | 0.43 |  |
| memeli | 29 | 909 | %17 | %33 | 0.44 |  |
| deniz omurgasızı | 6 | 212 | %50 | %37 | 0.00 |  |
| ? | 4 | 80 | %100 | %20 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| ünlem (!) | 13 | 938 | %8 | %36 | 0.43 |  |
| soru (?) | 27 | 909 | %26 | %38 | 0.48 |  |
| düz | 20 | 898 | %35 | %31 | 0.23 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.66), top3 (active, ağırlık 0.48), piksel (active, ağırlık 0.72), yakindan (active, ağırlık 1.18), reels (active, ağırlık 0.79), mini (active, ağırlık 2.42), gercek (trial, ağırlık 1.2), docmini (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-11-24T20:38 yakindan 109 izl. — Bu Masmavi Canlı 30 cm'ye Kadar Büyüyor! Adı Ne? # — **grup deniz omurgasızı zayıf (medyan 212); başlık uzun**
- 2026-11-25T17:00 teaser 52 izl. — Gözleri Beyni Kadar Büyük Olan Küçük Primat: Tarsi — **format teaser zayıf (medyan 80); saat 20 zayıf (medyan 115); grup ? zayıf (medyan 80); başlık uzun**
- 2026-11-25T17:41 yalan 83 izl. — Velella Hakkında 3 Bilgi: Hangisi Yalan? #shorts — **format yalan zayıf (medyan 103); saat 20 zayıf (medyan 115); grup deniz omurgasızı zayıf (medyan 212); bir önceki Short'tan 41 dk sonra yüklendi**
- 2026-11-25T17:44 tahmin 315 izl. — 10 cm'lik Kırmızı Kalemleri Var! Bu Canlı Ne? #sho — **saat 20 zayıf (medyan 115); grup deniz omurgasızı zayıf (medyan 212); bir önceki Short'tan 3 dk sonra yüklendi**
- 2026-11-25T17:57 ipucu 5 izl. — Bu Küçük Antilop Kayalarda Eşiyle Düet Yapıyor #sh — **format ipucu zayıf (medyan 44); saat 20 zayıf (medyan 115); bir önceki Short'tan 13 dk sonra yüklendi**
- 2026-11-26T17:43 yalan 101 izl. — Kırmızı Muntjak Hakkında 3 Bilgi: Hangisi Yalan? # — **format yalan zayıf (medyan 103); saat 20 zayıf (medyan 115); bir önceki Short'tan 18 dk sonra yüklendi; başlık uzun**
- 2026-11-26T22:31 ipucu 47 izl. — Bu Karides Dans Ederek Müşteri Çağırıyor. Adı Ne?  — **format ipucu zayıf (medyan 44); grup deniz omurgasızı zayıf (medyan 212); başlık uzun**
- 2026-11-27T19:27 kart 240 izl. — Hayvan Kartı: Sunda Kolugosu #shorts — **format kart zayıf (medyan 571)**
- 2026-11-28T17:00 teaser 56 izl. — Bacakları Zebra Gibi Ama Zürafanın Akrabası: Okapi — **format teaser zayıf (medyan 80); saat 20 zayıf (medyan 115); grup ? zayıf (medyan 80); başlık uzun**
- 2026-11-29T21:30 kart 235 izl. — Hayvan Kartı: Gökkuşağı Arıkuşu #shorts — **format kart zayıf (medyan 571); saat 0 zayıf (medyan 235)**
- 2026-11-29T21:34 yalan 103 izl. — Kaya Hiraksı Hakkında 3 Bilgi: Hangisi Yalan? #sho — **format yalan zayıf (medyan 103); saat 0 zayıf (medyan 235); bir önceki Short'tan 4 dk sonra yüklendi**
- 2026-12-02T17:00 teaser 115 izl. — 38 Gramlık Bu Kuş Kilimanjaro'dan Yükseğe Uçuyor # — **format teaser zayıf (medyan 80); saat 20 zayıf (medyan 115); grup ? zayıf (medyan 80); bir önceki Short'tan 54 dk sonra yüklendi; başlık uzun**
- 2026-12-04T08:06 yakindan 117 izl. — Bu Gökkuşağı Renkli Kuş Asya'yı Aşıyor. Adını Bili — **başlık uzun**
- 2026-12-04T10:07 top3 180 izl. — Amboina Kaplumbağası: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**
- 2026-12-05T17:00 teaser 103 izl. — Bu Balık Somon Gibi Şelalelerden Sıçrıyor: İnci Ke — **format teaser zayıf (medyan 80); saat 20 zayıf (medyan 115); grup ? zayıf (medyan 80); başlık uzun**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1087 izl. — reels — 23:00 — sürüngen — 16 Bin Newton Isırık Kuvveti: Tuzlu Su Timsahı #shorts
- 1067 izl. — yakindan — 20:00 — memeli — Bu Zebra Yabani Atların En Büyüğü. Adını Biliyor musun? #sho
- 1034 izl. — yakindan — 16:00 — memeli — Bu Minik Hayvan Fillerle Akraba. Adını Biliyor musun? #short
- 1023 izl. — mini — 23:00 — kuş — Bu kuş karnında 25 ml su taşıyor yavruları için! #shorts
- 1023 izl. — gercek — 16:00 — böcek/örümcek — Bu Kelebeğin Mavi Rengi Boya Değil. Gerçek mi? #shorts
- 1019 izl. — piksel — 20:00 — memeli — Bu Hayvan Pembe Salgı Çıkarıyor. Adını Biliyor musun? #short
- 1016 izl. — gercek — 19:00 — sürüngen — Bu İnce Burunlu Timsah 6 Metreye Kadar Uzuyor. Gerçek mi? #s
- 1012 izl. — yakindan — 20:00 — kuş — Bu Güvercinin Başında Dantel Gibi Bir Taç Var #shorts

## Belgeseller

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Abone | Başlık |
|---|---|---|---|---|---|---|---|
| 2026-11-02 | 36 | 995 | 0.2 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 31 | 408 | 0.7 | 29 | 6.3 dk (%21) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 27 | 122 | 0.5 | 30 | 4.7 dk (%15) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 24 | 321 | 0.5 | 28 | 4.8 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 20 | 134 | 0.0 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 17 | 253 | 2.7 | 29 | 5.3 dk (%18) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 13 | 157 | 0.8 | 31 | 4.0 dk (%13) | 0 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 10 | 160 | 0.3 | 29 | 4.1 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 6 | 277 | 46.0 | 27 | 4.5 dk (%17) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 3 | 306 | 100.0 | 29 | 3.6 dk (%12) | 0 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |

## Geçmiş kararlar

- 2026-11-30 01:44 grup Short'a çevrilmiyor: deniz omurgasızı (medyan 144, genel 866)
- 2026-11-30 01:50 belgesel tanıtım Short'ları durduruldu: 7 tanıtımın medyanı 87 (quiz Short medyanı 866); kota quiz Short'lara gidiyor
- 2026-11-30 02:10 belgesel tarzı Reels Short'ları geri geldi (format reels, ağırlık 2.0): abone/1000 1.20 vs kurgular 0.12
- 2026-11-30 GROWTH: yeni format mini (MİNİ BELGESEL) trial 1.2: belgesel anlatımı kurgularda abone getiriyor mu?
- 2026-12-02 05:15 format kaldırıldı: yalan (2026-12-02 05:15: medyan 103 (genel 777), takılma %60)
- 2026-12-02 17:17 format kaldırıldı: kart (2026-12-02 17:17: medyan 421 (genel 859), takılma %40)
- 2026-12-03 GROWTH: yeni format gercek (GERÇEK Mİ?) trial 1.2: 7 günlük medyan yerinde sayıyor (859→~900), iddia+oylama kancası yorum/abone getiriyor mu?

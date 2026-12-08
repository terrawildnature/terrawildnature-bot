# YouTube büyüme raporu — 2026-12-08 18:12 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **95**, toplam izlenme 122516, video 154
- Abone değişimi: son 1 gün 2, son 7 gün 13 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **899** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.38). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 32 | 798 | 19149 |
| 2026-11-30 | 27 | 923 | 22039 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| gercek | 3 | 1016 | %0 | %36 | 1.00 | trial |
| yakindan | 8 | 1006 | %25 | %37 | 0.31 | active |
| mini | 4 | 955 | %0 | %29 | 0.97 | trial |
| docmini | 1 | 938 | %0 | %0 | 0.00 | trial |
| tahmin | 5 | 935 | %0 | %47 | 0.24 | active |
| piksel | 9 | 909 | %11 | %38 | 0.27 | active |
| reels | 6 | 907 | %0 | %29 | 0.21 | active |
| top3 | 8 | 786 | %25 | %41 | 0.17 | active |
| kart | 4 | 662 | %25 | %35 | 0.00 | retired |
| yalan | 4 | 102 | %75 | %26 | 0.87 | retired |
| teaser | 4 | 80 | %100 | %18 | 0.00 |  |
| ipucu | 4 | 44 | %75 | %47 | 1.17 | retired |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 18 | 1 | 999 | %0 | %38 | 0.00 |  |
| 16 | 5 | 997 | %0 | %38 | 0.74 |  |
| 22 | 3 | 985 | %0 | %60 | 0.42 |  |
| 4 | 1 | 985 | %0 | %69 | 0.00 |  |
| 23 | 6 | 960 | %17 | %35 | 0.78 |  |
| 10 | 3 | 932 | %0 | %28 | 0.00 |  |
| 19 | 4 | 928 | %0 | %35 | 0.26 |  |
| 11 | 3 | 923 | %33 | %33 | 0.50 |  |
| 2 | 1 | 920 | %0 | %37 | 0.00 |  |
| 13 | 5 | 903 | %20 | %37 | 0.00 |  |
| 1 | 5 | 859 | %20 | %40 | 0.59 |  |
| 21 | 6 | 811 | %33 | %43 | 0.26 |  |
| 0 | 3 | 235 | %67 | %39 | 0.93 |  |
| 20 | 14 | 144 | %57 | %31 | 0.17 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 47 | 903 | %23 | %37 | 0.43 |  |
| <60 dk | 13 | 421 | %38 | %34 | 0.14 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| böcek/örümcek | 1 | 1023 | %0 | %40 | 1.95 |  |
| sürüngen | 11 | 985 | %9 | %39 | 0.20 |  |
| kuş | 9 | 910 | %22 | %36 | 0.43 |  |
| memeli | 27 | 909 | %15 | %34 | 0.43 |  |
| deniz omurgasızı | 8 | 144 | %62 | %38 | 0.00 |  |
| ? | 4 | 80 | %100 | %18 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| soru (?) | 28 | 916 | %29 | %39 | 0.47 |  |
| ünlem (!) | 13 | 899 | %15 | %38 | 0.45 |  |
| düz | 19 | 898 | %32 | %31 | 0.18 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.68), top3 (active, ağırlık 0.38), piksel (active, ağırlık 0.73), yakindan (active, ağırlık 1.04), reels (active, ağırlık 0.57), mini (trial, ağırlık 1.2), gercek (trial, ağırlık 1.2), docmini (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-11-24T18:22 ipucu 41 izl. — Memeli Ama Yumurtluyor! Bu Hayvanı Tanıyor musun?  — **format ipucu zayıf (medyan 44); başlık uzun**
- 2026-11-24T20:38 yakindan 109 izl. — Bu Masmavi Canlı 30 cm'ye Kadar Büyüyor! Adı Ne? # — **grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-25T17:00 teaser 52 izl. — Gözleri Beyni Kadar Büyük Olan Küçük Primat: Tarsi — **format teaser zayıf (medyan 80); saat 20 zayıf (medyan 144); grup ? zayıf (medyan 80); başlık uzun**
- 2026-11-25T17:41 yalan 83 izl. — Velella Hakkında 3 Bilgi: Hangisi Yalan? #shorts — **format yalan zayıf (medyan 102); saat 20 zayıf (medyan 144); grup deniz omurgasızı zayıf (medyan 144); bir önceki Short'tan 41 dk sonra yüklendi**
- 2026-11-25T17:44 tahmin 315 izl. — 10 cm'lik Kırmızı Kalemleri Var! Bu Canlı Ne? #sho — **saat 20 zayıf (medyan 144); grup deniz omurgasızı zayıf (medyan 144); bir önceki Short'tan 3 dk sonra yüklendi**
- 2026-11-25T17:57 ipucu 5 izl. — Bu Küçük Antilop Kayalarda Eşiyle Düet Yapıyor #sh — **format ipucu zayıf (medyan 44); saat 20 zayıf (medyan 144); bir önceki Short'tan 13 dk sonra yüklendi**
- 2026-11-26T17:43 yalan 101 izl. — Kırmızı Muntjak Hakkında 3 Bilgi: Hangisi Yalan? # — **format yalan zayıf (medyan 102); saat 20 zayıf (medyan 144); bir önceki Short'tan 18 dk sonra yüklendi; başlık uzun**
- 2026-11-26T22:31 ipucu 47 izl. — Bu Karides Dans Ederek Müşteri Çağırıyor. Adı Ne?  — **format ipucu zayıf (medyan 44); grup deniz omurgasızı zayıf (medyan 144); başlık uzun**
- 2026-11-28T17:00 teaser 56 izl. — Bacakları Zebra Gibi Ama Zürafanın Akrabası: Okapi — **format teaser zayıf (medyan 80); saat 20 zayıf (medyan 144); grup ? zayıf (medyan 80); başlık uzun**
- 2026-11-29T21:30 kart 235 izl. — Hayvan Kartı: Gökkuşağı Arıkuşu #shorts — **format kart zayıf (medyan 662); saat 0 zayıf (medyan 235)**
- 2026-11-29T21:34 yalan 103 izl. — Kaya Hiraksı Hakkında 3 Bilgi: Hangisi Yalan? #sho — **format yalan zayıf (medyan 102); saat 0 zayıf (medyan 235); bir önceki Short'tan 4 dk sonra yüklendi**
- 2026-12-02T17:00 teaser 115 izl. — 38 Gramlık Bu Kuş Kilimanjaro'dan Yükseğe Uçuyor # — **format teaser zayıf (medyan 80); saat 20 zayıf (medyan 144); grup ? zayıf (medyan 80); bir önceki Short'tan 54 dk sonra yüklendi; başlık uzun**
- 2026-12-04T08:06 yakindan 117 izl. — Bu Gökkuşağı Renkli Kuş Asya'yı Aşıyor. Adını Bili — **başlık uzun**
- 2026-12-04T10:07 top3 180 izl. — Amboina Kaplumbağası: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**
- 2026-12-05T17:00 teaser 103 izl. — Bu Balık Somon Gibi Şelalelerden Sıçrıyor: İnci Ke — **format teaser zayıf (medyan 80); saat 20 zayıf (medyan 144); grup ? zayıf (medyan 80); başlık uzun**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1087 izl. — reels — 23:00 — sürüngen — 16 Bin Newton Isırık Kuvveti: Tuzlu Su Timsahı #shorts
- 1067 izl. — yakindan — 20:00 — memeli — Bu Zebra Yabani Atların En Büyüğü. Adını Biliyor musun? #sho
- 1057 izl. — yakindan — 21:00 — memeli — 600 Metreye Dalıp 1 Saat Kalıyor! Bu Hayvan Ne? #shorts
- 1034 izl. — yakindan — 16:00 — memeli — Bu Minik Hayvan Fillerle Akraba. Adını Biliyor musun? #short
- 1023 izl. — mini — 23:00 — kuş — Bu kuş karnında 25 ml su taşıyor yavruları için! #shorts
- 1023 izl. — gercek — 16:00 — böcek/örümcek — Bu Kelebeğin Mavi Rengi Boya Değil. Gerçek mi? #shorts
- 1019 izl. — piksel — 20:00 — memeli — Bu Hayvan Pembe Salgı Çıkarıyor. Adını Biliyor musun? #short
- 1016 izl. — gercek — 19:00 — sürüngen — Bu İnce Burunlu Timsah 6 Metreye Kadar Uzuyor. Gerçek mi? #s

## Belgeseller

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Abone | Başlık |
|---|---|---|---|---|---|---|---|
| 2026-11-02 | 36 | 995 | 0.2 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 30 | 408 | 0.8 | 29 | 6.3 dk (%21) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 26 | 122 | 0.8 | 30 | 4.7 dk (%15) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 23 | 320 | 0.3 | 28 | 4.8 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 19 | 134 | 0.0 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 16 | 246 | 1.7 | 29 | 5.3 dk (%18) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 12 | 157 | 0.8 | 31 | 4.0 dk (%13) | 0 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 9 | 160 | 1.3 | 29 | 4.1 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 5 | 277 | 55.2 | 27 | 4.5 dk (%17) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 2 | 274 | 134.0 | 29 | 2.6 dk (%9) | 0 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |

## Geçmiş kararlar

- 2026-11-30 01:44 grup Short'a çevrilmiyor: deniz omurgasızı (medyan 144, genel 866)
- 2026-11-30 01:50 belgesel tanıtım Short'ları durduruldu: 7 tanıtımın medyanı 87 (quiz Short medyanı 866); kota quiz Short'lara gidiyor
- 2026-11-30 02:10 belgesel tarzı Reels Short'ları geri geldi (format reels, ağırlık 2.0): abone/1000 1.20 vs kurgular 0.12
- 2026-11-30 GROWTH: yeni format mini (MİNİ BELGESEL) trial 1.2: belgesel anlatımı kurgularda abone getiriyor mu?
- 2026-12-02 05:15 format kaldırıldı: yalan (2026-12-02 05:15: medyan 103 (genel 777), takılma %60)
- 2026-12-02 17:17 format kaldırıldı: kart (2026-12-02 17:17: medyan 421 (genel 859), takılma %40)
- 2026-12-03 GROWTH: yeni format gercek (GERÇEK Mİ?) trial 1.2: 7 günlük medyan yerinde sayıyor (859→~900), iddia+oylama kancası yorum/abone getiriyor mu?

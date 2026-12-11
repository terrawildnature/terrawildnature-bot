# YouTube büyüme raporu — 2026-12-11 12:23 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **98**, toplam izlenme 136486, video 168
- Abone değişimi: son 1 gün 3, son 7 gün 9 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **902** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.41). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 35 | 859 | 21240 |
| 2026-11-30 | 25 | 935 | 20425 |
| 2026-12-07 | 11 | 816 | 7597 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 7 | 999 | %29 | %36 | 0.38 | active |
| gercek | 6 | 976 | %0 | %33 | 0.54 | active |
| mini | 6 | 950 | %0 | %30 | 1.10 | active |
| reels | 5 | 946 | %0 | %33 | 0.21 | active |
| docmini | 1 | 938 | %0 | %38 | 0.00 | trial |
| tahmin | 7 | 935 | %0 | %42 | 0.35 | active |
| piksel | 10 | 904 | %10 | %36 | 0.27 | active |
| top3 | 5 | 687 | %20 | %42 | 0.26 | active |
| kart | 3 | 240 | %67 | %34 | 0.00 | retired |
| teaser | 3 | 103 | %100 | %20 | 0.00 |  |
| yalan | 4 | 102 | %75 | %24 | 0.00 | retired |
| ipucu | 3 | 47 | %67 | %48 | 1.25 | retired |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 18 | 2 | 988 | %0 | %40 | 0.00 |  |
| 22 | 3 | 985 | %33 | %60 | 0.45 |  |
| 23 | 8 | 980 | %0 | %34 | 0.71 |  |
| 19 | 6 | 973 | %0 | %34 | 0.00 |  |
| 11 | 3 | 923 | %33 | %33 | 0.49 |  |
| 13 | 6 | 919 | %17 | %37 | 0.44 |  |
| 16 | 6 | 917 | %17 | %35 | 0.81 |  |
| 10 | 5 | 909 | %20 | %38 | 0.00 |  |
| 1 | 5 | 874 | %20 | %39 | 0.29 |  |
| 21 | 1 | 736 | %0 | %48 | 1.34 |  |
| 0 | 3 | 235 | %67 | %39 | 0.93 |  |
| 20 | 12 | 215 | %50 | %31 | 0.17 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 51 | 910 | %18 | %36 | 0.42 |  |
| <60 dk | 9 | 115 | %56 | %29 | 0.27 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| böcek/örümcek | 1 | 1023 | %0 | %40 | 1.96 |  |
| sürüngen | 11 | 935 | %18 | %42 | 0.35 |  |
| kuş | 14 | 922 | %21 | %35 | 0.43 |  |
| memeli | 27 | 903 | %15 | %33 | 0.38 |  |
| deniz omurgasızı | 4 | 199 | %50 | %37 | 0.00 |  |
| ? | 3 | 103 | %100 | %20 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| soru (?) | 32 | 928 | %22 | %37 | 0.41 |  |
| ünlem (!) | 12 | 924 | %8 | %36 | 0.65 |  |
| düz | 16 | 898 | %38 | %33 | 0.19 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.92), top3 (active, ağırlık 0.37), piksel (active, ağırlık 0.67), yakindan (active, ağırlık 1.14), reels (active, ağırlık 0.55), mini (active, ağırlık 2.21), gercek (active, ağırlık 1.54), docmini (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-11-25T17:41 yalan 83 izl. — Velella Hakkında 3 Bilgi: Hangisi Yalan? #shorts — **format yalan zayıf (medyan 102); saat 20 zayıf (medyan 215); grup deniz omurgasızı zayıf (medyan 199); bir önceki Short'tan 41 dk sonra yüklendi**
- 2026-11-25T17:44 tahmin 315 izl. — 10 cm'lik Kırmızı Kalemleri Var! Bu Canlı Ne? #sho — **saat 20 zayıf (medyan 215); grup deniz omurgasızı zayıf (medyan 199); bir önceki Short'tan 3 dk sonra yüklendi**
- 2026-11-25T17:57 ipucu 5 izl. — Bu Küçük Antilop Kayalarda Eşiyle Düet Yapıyor #sh — **format ipucu zayıf (medyan 47); saat 20 zayıf (medyan 215); bir önceki Short'tan 13 dk sonra yüklendi**
- 2026-11-26T17:43 yalan 101 izl. — Kırmızı Muntjak Hakkında 3 Bilgi: Hangisi Yalan? # — **format yalan zayıf (medyan 102); saat 20 zayıf (medyan 215); bir önceki Short'tan 18 dk sonra yüklendi; başlık uzun**
- 2026-11-26T22:31 ipucu 47 izl. — Bu Karides Dans Ederek Müşteri Çağırıyor. Adı Ne?  — **format ipucu zayıf (medyan 47); grup deniz omurgasızı zayıf (medyan 199); başlık uzun**
- 2026-11-27T19:27 kart 240 izl. — Hayvan Kartı: Sunda Kolugosu #shorts — **format kart zayıf (medyan 240)**
- 2026-11-28T17:00 teaser 56 izl. — Bacakları Zebra Gibi Ama Zürafanın Akrabası: Okapi — **format teaser zayıf (medyan 103); saat 20 zayıf (medyan 215); grup ? zayıf (medyan 103); başlık uzun**
- 2026-11-29T21:30 kart 235 izl. — Hayvan Kartı: Gökkuşağı Arıkuşu #shorts — **format kart zayıf (medyan 240); saat 0 zayıf (medyan 235)**
- 2026-11-29T21:34 yalan 103 izl. — Kaya Hiraksı Hakkında 3 Bilgi: Hangisi Yalan? #sho — **format yalan zayıf (medyan 102); saat 0 zayıf (medyan 235); bir önceki Short'tan 4 dk sonra yüklendi**
- 2026-12-02T17:00 teaser 115 izl. — 38 Gramlık Bu Kuş Kilimanjaro'dan Yükseğe Uçuyor # — **format teaser zayıf (medyan 103); saat 20 zayıf (medyan 215); grup ? zayıf (medyan 103); bir önceki Short'tan 54 dk sonra yüklendi; başlık uzun**
- 2026-12-04T08:06 yakindan 117 izl. — Bu Gökkuşağı Renkli Kuş Asya'yı Aşıyor. Adını Bili — **başlık uzun**
- 2026-12-04T10:07 top3 180 izl. — Amboina Kaplumbağası: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**
- 2026-12-05T17:00 teaser 103 izl. — Bu Balık Somon Gibi Şelalelerden Sıçrıyor: İnci Ke — **format teaser zayıf (medyan 103); saat 20 zayıf (medyan 215); grup ? zayıf (medyan 103); başlık uzun**
- 2026-12-07T07:03 yakindan 17 izl. — Başı 5 Renkli Bu Dev Akbabanın Adını Biliyor musun — **başlık uzun**
- 2026-12-08T13:03 piksel 152 izl. — Bu Yılan Çıngıraklı Yılanları Yiyor. Adını Biliyor — **başlık uzun**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1087 izl. — reels — 23:00 — sürüngen — 16 Bin Newton Isırık Kuvveti: Tuzlu Su Timsahı #shorts
- 1067 izl. — yakindan — 20:00 — memeli — Bu Zebra Yabani Atların En Büyüğü. Adını Biliyor musun? #sho
- 1041 izl. — gercek — 19:00 — memeli — Bu Antilop Diz Boyu Suda Koşarak Kaçıyor. Gerçek mi? #shorts
- 1034 izl. — yakindan — 16:00 — memeli — Bu Minik Hayvan Fillerle Akraba. Adını Biliyor musun? #short
- 1023 izl. — mini — 23:00 — kuş — Bu kuş karnında 25 ml su taşıyor yavruları için! #shorts
- 1023 izl. — gercek — 16:00 — böcek/örümcek — Bu Kelebeğin Mavi Rengi Boya Değil. Gerçek mi? #shorts
- 1019 izl. — piksel — 20:00 — memeli — Bu Hayvan Pembe Salgı Çıkarıyor. Adını Biliyor musun? #short
- 1016 izl. — gercek — 19:00 — sürüngen — Bu İnce Burunlu Timsah 6 Metreye Kadar Uzuyor. Gerçek mi? #s

## Belgeseller

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Abone | Başlık |
|---|---|---|---|---|---|---|---|
| 2026-11-02 | 38 | 995 | 0.2 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 33 | 408 | 0.7 | 29 | 6.3 dk (%21) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 29 | 122 | 0.0 | 30 | 4.7 dk (%15) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 26 | 323 | 0.7 | 28 | 4.8 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 22 | 134 | 0.0 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 19 | 256 | 2.5 | 29 | 5.2 dk (%17) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 15 | 159 | 0.8 | 31 | 3.9 dk (%12) | 1 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 12 | 160 | 0.0 | 29 | 4.1 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 8 | 277 | 19.5 | 27 | 4.5 dk (%17) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 5 | 318 | 62.4 | 29 | 3.8 dk (%13) | 1 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |
| 2026-12-09 | 1 | 4 | 4.0 | 30 |  |  | Dünyanın En Uzun Göçünü Yapan Hayvanlar [5C1vnaBjHs4] |

## Geçmiş kararlar

- 2026-11-30 01:44 grup Short'a çevrilmiyor: deniz omurgasızı (medyan 144, genel 866)
- 2026-11-30 01:50 belgesel tanıtım Short'ları durduruldu: 7 tanıtımın medyanı 87 (quiz Short medyanı 866); kota quiz Short'lara gidiyor
- 2026-11-30 02:10 belgesel tarzı Reels Short'ları geri geldi (format reels, ağırlık 2.0): abone/1000 1.20 vs kurgular 0.12
- 2026-11-30 GROWTH: yeni format mini (MİNİ BELGESEL) trial 1.2: belgesel anlatımı kurgularda abone getiriyor mu?
- 2026-12-02 05:15 format kaldırıldı: yalan (2026-12-02 05:15: medyan 103 (genel 777), takılma %60)
- 2026-12-02 17:17 format kaldırıldı: kart (2026-12-02 17:17: medyan 421 (genel 859), takılma %40)
- 2026-12-03 GROWTH: yeni format gercek (GERÇEK Mİ?) trial 1.2: 7 günlük medyan yerinde sayıyor (859→~900), iddia+oylama kancası yorum/abone getiriyor mu?
- 2026-12-10 GROWTH: yakindan kanca kadrajı düzeltildi (focus): kral akbaba Short'unun ilk 2,4 sn'si boş gökyüzüydü (17 izl.); yeni format yok (7 gün medyanı 899→930)

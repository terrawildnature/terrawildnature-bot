# YouTube büyüme raporu — 2026-12-11 18:24 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **99**, toplam izlenme 137704, video 170
- Abone değişimi: son 1 gün 2, son 7 gün 9 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **902** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.39). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 35 | 859 | 21240 |
| 2026-11-30 | 25 | 923 | 20166 |
| 2026-12-07 | 13 | 909 | 9639 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 8 | 1006 | %25 | %36 | 0.38 | active |
| gercek | 6 | 976 | %0 | %33 | 0.54 | active |
| docmini | 1 | 938 | %0 | %38 | 0.00 | trial |
| tahmin | 6 | 936 | %0 | %44 | 0.37 | active |
| reels | 6 | 924 | %0 | %31 | 0.18 | active |
| mini | 7 | 909 | %0 | %28 | 0.91 | active |
| piksel | 9 | 899 | %11 | %36 | 0.31 | active |
| top3 | 5 | 687 | %20 | %42 | 0.26 | active |
| kart | 3 | 240 | %67 | %34 | 0.00 | retired |
| yalan | 3 | 103 | %67 | %25 | 0.00 | retired |
| teaser | 3 | 103 | %100 | %20 | 0.00 |  |
| ipucu | 3 | 47 | %67 | %48 | 1.25 | retired |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 18 | 2 | 988 | %0 | %40 | 0.00 |  |
| 22 | 3 | 985 | %33 | %60 | 0.45 |  |
| 19 | 6 | 973 | %0 | %34 | 0.00 |  |
| 23 | 7 | 970 | %0 | %33 | 0.67 |  |
| 16 | 7 | 936 | %14 | %35 | 0.81 |  |
| 11 | 3 | 923 | %33 | %33 | 0.49 |  |
| 13 | 8 | 919 | %12 | %34 | 0.37 |  |
| 10 | 5 | 899 | %20 | %35 | 0.00 |  |
| 1 | 5 | 874 | %20 | %39 | 0.29 |  |
| 21 | 1 | 736 | %0 | %48 | 1.34 |  |
| 20 | 10 | 508 | %50 | %31 | 0.18 |  |
| 0 | 3 | 235 | %67 | %39 | 0.93 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 53 | 909 | %17 | %35 | 0.40 |  |
| <60 dk | 7 | 115 | %57 | %29 | 0.30 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| böcek/örümcek | 1 | 1023 | %0 | %40 | 1.96 |  |
| kuş | 14 | 922 | %21 | %36 | 0.36 |  |
| sürüngen | 12 | 917 | %17 | %41 | 0.31 |  |
| memeli | 28 | 902 | %14 | %33 | 0.38 |  |
| deniz omurgasızı | 2 | 473 | %50 | %47 | 0.00 |  |
| ? | 3 | 103 | %100 | %20 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| soru (?) | 29 | 935 | %21 | %37 | 0.44 |  |
| ünlem (!) | 13 | 909 | %8 | %36 | 0.55 |  |
| düz | 18 | 898 | %33 | %33 | 0.18 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 1.02), top3 (active, ağırlık 0.39), piksel (active, ağırlık 0.79), yakindan (active, ağırlık 1.21), reels (active, ağırlık 0.52), mini (active, ağırlık 2.03), gercek (active, ağırlık 1.61), docmini (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-11-25T17:57 ipucu 5 izl. — Bu Küçük Antilop Kayalarda Eşiyle Düet Yapıyor #sh — **format ipucu zayıf (medyan 47); saat 20 zayıf (medyan 508); bir önceki Short'tan 13 dk sonra yüklendi**
- 2026-11-26T17:43 yalan 101 izl. — Kırmızı Muntjak Hakkında 3 Bilgi: Hangisi Yalan? # — **format yalan zayıf (medyan 103); saat 20 zayıf (medyan 508); bir önceki Short'tan 18 dk sonra yüklendi; başlık uzun**
- 2026-11-26T22:31 ipucu 47 izl. — Bu Karides Dans Ederek Müşteri Çağırıyor. Adı Ne?  — **format ipucu zayıf (medyan 47); başlık uzun**
- 2026-11-27T19:27 kart 240 izl. — Hayvan Kartı: Sunda Kolugosu #shorts — **format kart zayıf (medyan 240)**
- 2026-11-28T17:00 teaser 56 izl. — Bacakları Zebra Gibi Ama Zürafanın Akrabası: Okapi — **format teaser zayıf (medyan 103); saat 20 zayıf (medyan 508); grup ? zayıf (medyan 103); başlık uzun**
- 2026-11-29T21:30 kart 235 izl. — Hayvan Kartı: Gökkuşağı Arıkuşu #shorts — **format kart zayıf (medyan 240); saat 0 zayıf (medyan 235)**
- 2026-11-29T21:34 yalan 103 izl. — Kaya Hiraksı Hakkında 3 Bilgi: Hangisi Yalan? #sho — **format yalan zayıf (medyan 103); saat 0 zayıf (medyan 235); bir önceki Short'tan 4 dk sonra yüklendi**
- 2026-12-02T17:00 teaser 115 izl. — 38 Gramlık Bu Kuş Kilimanjaro'dan Yükseğe Uçuyor # — **format teaser zayıf (medyan 103); saat 20 zayıf (medyan 508); grup ? zayıf (medyan 103); bir önceki Short'tan 54 dk sonra yüklendi; başlık uzun**
- 2026-12-04T08:06 yakindan 117 izl. — Bu Gökkuşağı Renkli Kuş Asya'yı Aşıyor. Adını Bili — **başlık uzun**
- 2026-12-04T10:07 top3 180 izl. — Amboina Kaplumbağası: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**
- 2026-12-05T17:00 teaser 103 izl. — Bu Balık Somon Gibi Şelalelerden Sıçrıyor: İnci Ke — **format teaser zayıf (medyan 103); saat 20 zayıf (medyan 508); grup ? zayıf (medyan 103); başlık uzun**
- 2026-12-07T07:03 yakindan 17 izl. — Başı 5 Renkli Bu Dev Akbabanın Adını Biliyor musun — **başlık uzun**
- 2026-12-08T13:03 piksel 152 izl. — Bu Yılan Çıngıraklı Yılanları Yiyor. Adını Biliyor — **başlık uzun**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1087 izl. — reels — 23:00 — sürüngen — 16 Bin Newton Isırık Kuvveti: Tuzlu Su Timsahı #shorts
- 1067 izl. — yakindan — 20:00 — memeli — Bu Zebra Yabani Atların En Büyüğü. Adını Biliyor musun? #sho
- 1041 izl. — gercek — 19:00 — memeli — Bu Antilop Diz Boyu Suda Koşarak Kaçıyor. Gerçek mi? #shorts
- 1038 izl. — yakindan — 13:00 — memeli — Bu Yırtıcı Afrika'nın En Yaygın Büyük Etoburu. Adını Biliyor
- 1034 izl. — yakindan — 16:00 — memeli — Bu Minik Hayvan Fillerle Akraba. Adını Biliyor musun? #short
- 1023 izl. — gercek — 16:00 — böcek/örümcek — Bu Kelebeğin Mavi Rengi Boya Değil. Gerçek mi? #shorts
- 1019 izl. — piksel — 20:00 — memeli — Bu Hayvan Pembe Salgı Çıkarıyor. Adını Biliyor musun? #short
- 1016 izl. — gercek — 19:00 — sürüngen — Bu İnce Burunlu Timsah 6 Metreye Kadar Uzuyor. Gerçek mi? #s

## Belgeseller

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Abone | Başlık |
|---|---|---|---|---|---|---|---|
| 2026-11-02 | 39 | 995 | 0.2 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 33 | 408 | 0.7 | 29 | 6.3 dk (%21) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 29 | 122 | 0.0 | 30 | 4.7 dk (%15) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 26 | 323 | 0.7 | 28 | 4.8 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 22 | 135 | 0.2 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 19 | 256 | 2.5 | 29 | 5.2 dk (%17) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 15 | 159 | 0.8 | 31 | 3.9 dk (%12) | 1 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 12 | 161 | 0.2 | 29 | 4.1 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 8 | 277 | 18.3 | 27 | 4.5 dk (%17) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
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

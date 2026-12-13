# YouTube büyüme raporu — 2026-12-13 12:30 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **106**, toplam izlenme 147037, video 179
- Abone değişimi: son 1 gün 5, son 7 gün 16 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **922** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.37). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 3 | 818 | 1787 |
| 2026-11-23 | 32 | 866 | 19646 |
| 2026-11-30 | 26 | 922 | 21146 |
| 2026-12-07 | 21 | 970 | 17015 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| gercek | 5 | 1016 | %0 | %34 | 0.41 | active |
| yakindan | 8 | 1006 | %25 | %37 | 0.32 | active |
| mini | 10 | 989 | %0 | %29 | 0.72 | active |
| tahmin | 6 | 936 | %0 | %42 | 0.18 | active |
| reels | 8 | 928 | %0 | %30 | 0.26 | active |
| piksel | 8 | 904 | %12 | %36 | 0.31 | active |
| ipucu | 1 | 736 | %0 | %49 | 1.34 | retired |
| top3 | 5 | 687 | %20 | %39 | 0.26 | active |
| docmini | 2 | 580 | %50 | %40 | 0.00 | trial |
| yalan | 2 | 488 | %50 | %24 | 0.00 | retired |
| kart | 2 | 238 | %100 | %36 | 0.00 | retired |
| teaser | 3 | 103 | %100 | %20 | 0.00 |  |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 19 | 9 | 1000 | %0 | %35 | 0.34 |  |
| 18 | 2 | 988 | %0 | %40 | 0.00 |  |
| 11 | 4 | 986 | %25 | %32 | 0.48 |  |
| 23 | 10 | 980 | %10 | %35 | 0.57 |  |
| 16 | 8 | 966 | %12 | %34 | 0.29 |  |
| 13 | 8 | 919 | %12 | %36 | 0.30 |  |
| 10 | 6 | 904 | %17 | %37 | 0.00 |  |
| 1 | 3 | 874 | %0 | %39 | 0.41 |  |
| 21 | 1 | 736 | %0 | %49 | 1.34 |  |
| 22 | 1 | 240 | %100 | %29 | 0.00 |  |
| 0 | 3 | 235 | %67 | %39 | 0.93 |  |
| 20 | 5 | 115 | %60 | %25 | 0.42 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 56 | 922 | %16 | %35 | 0.36 |  |
| <60 dk | 4 | 567 | %50 | %31 | 0.43 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| kuş | 18 | 936 | %22 | %37 | 0.31 |  |
| memeli | 27 | 932 | %7 | %33 | 0.47 |  |
| sürüngen | 12 | 917 | %17 | %39 | 0.21 |  |
| ? | 3 | 103 | %100 | %20 | 0.00 |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| ünlem (!) | 17 | 938 | %12 | %35 | 0.52 |  |
| soru (?) | 26 | 935 | %15 | %37 | 0.34 |  |
| düz | 17 | 903 | %29 | %30 | 0.24 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.52), top3 (active, ağırlık 0.4), piksel (active, ağırlık 0.83), yakindan (active, ağırlık 1.04), reels (active, ağırlık 0.73), mini (active, ağırlık 2.25), gercek (active, ağırlık 1.36), docmini (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-11-27T19:27 kart 240 izl. — Hayvan Kartı: Sunda Kolugosu #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**
- 2026-11-28T17:00 teaser 56 izl. — Bacakları Zebra Gibi Ama Zürafanın Akrabası: Okapi — **format teaser zayıf (medyan 103); saat 20 zayıf (medyan 115); grup ? zayıf (medyan 103); başlık uzun**
- 2026-11-29T21:30 kart 235 izl. — Hayvan Kartı: Gökkuşağı Arıkuşu #shorts — **saat 0 zayıf (medyan 235)**
- 2026-11-29T21:34 yalan 103 izl. — Kaya Hiraksı Hakkında 3 Bilgi: Hangisi Yalan? #sho — **saat 0 zayıf (medyan 235); bir önceki Short'tan 4 dk sonra yüklendi**
- 2026-12-02T17:00 teaser 115 izl. — 38 Gramlık Bu Kuş Kilimanjaro'dan Yükseğe Uçuyor # — **format teaser zayıf (medyan 103); saat 20 zayıf (medyan 115); grup ? zayıf (medyan 103); bir önceki Short'tan 54 dk sonra yüklendi; başlık uzun**
- 2026-12-04T08:06 yakindan 117 izl. — Bu Gökkuşağı Renkli Kuş Asya'yı Aşıyor. Adını Bili — **başlık uzun**
- 2026-12-04T10:07 top3 180 izl. — Amboina Kaplumbağası: 3 Süper Gücü Var! #shorts — **format top3 zayıf (medyan 687)**
- 2026-12-05T17:00 teaser 103 izl. — Bu Balık Somon Gibi Şelalelerden Sıçrıyor: İnci Ke — **format teaser zayıf (medyan 103); saat 20 zayıf (medyan 115); grup ? zayıf (medyan 103); başlık uzun**
- 2026-12-07T07:03 yakindan 17 izl. — Başı 5 Renkli Bu Dev Akbabanın Adını Biliyor musun — **başlık uzun**
- 2026-12-08T13:03 piksel 152 izl. — Bu Yılan Çıngıraklı Yılanları Yiyor. Adını Biliyor — **başlık uzun**
- 2026-12-09T20:04 docmini 222 izl. — 3 gramlık bu kuş 3.200 km uçuyor kışı geçirmek içi — **başlık uzun**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1087 izl. — reels — 23:00 — sürüngen — 16 Bin Newton Isırık Kuvveti: Tuzlu Su Timsahı #shorts
- 1068 izl. — tahmin — 13:00 — kuş — Bu Küçük Kuş Dev Bir Apartman Yapıyor. Adını Biliyor musun? 
- 1067 izl. — yakindan — 20:00 — memeli — Bu Zebra Yabani Atların En Büyüğü. Adını Biliyor musun? #sho
- 1041 izl. — gercek — 19:00 — memeli — Bu Antilop Diz Boyu Suda Koşarak Kaçıyor. Gerçek mi? #shorts
- 1038 izl. — yakindan — 13:00 — memeli — Bu Yırtıcı Afrika'nın En Yaygın Büyük Etoburu. Adını Biliyor
- 1034 izl. — yakindan — 16:00 — memeli — Bu Minik Hayvan Fillerle Akraba. Adını Biliyor musun? #short
- 1032 izl. — mini — 11:00 — memeli — Bal Oposumu: Bu hayvanın yavrusu sadece 5 miligram doğuyor! 
- 1031 izl. — gercek — 19:00 — memeli — Bu Antilop Havaya 2 Metre Zıplıyor. Gerçek mi? #shorts

## Belgeseller

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Abone | Başlık |
|---|---|---|---|---|---|---|---|
| 2026-11-02 | 40 | 995 | 0.0 | 30 | 4.2 dk (%14) | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 35 | 408 | 0.2 | 29 | 6.3 dk (%21) | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 31 | 122 | 0.0 | 30 | 4.7 dk (%15) | 0 | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 28 | 328 | 1.5 | 28 | 4.8 dk (%17) | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 24 | 135 | 0.2 | 29 | 3.5 dk (%12) | 0 | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 21 | 258 | 2.2 | 29 | 5.1 dk (%17) | 0 | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 17 | 160 | 1.0 | 31 | 3.9 dk (%12) | 1 | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 14 | 161 | 0.2 | 29 | 4.1 dk (%14) | 0 | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 10 | 278 | 0.2 | 27 | 4.5 dk (%17) | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 7 | 329 | 30.5 | 29 | 4.1 dk (%14) | 1 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |
| 2026-12-09 | 3 | 15 | 5.0 | 30 | 0.3 dk (%1) | 0 | Dünyanın En Uzun Göçünü Yapan Hayvanlar [5C1vnaBjHs4] |
| 2026-12-12 | 0 | 5 |  | 11 |  |  | Dünyanın En Garip Görünümlü Hayvanları: Bunlar Gerçek mi? [troNkjrFRkM] |

## Geçmiş kararlar

- 2026-11-30 01:44 grup Short'a çevrilmiyor: deniz omurgasızı (medyan 144, genel 866)
- 2026-11-30 01:50 belgesel tanıtım Short'ları durduruldu: 7 tanıtımın medyanı 87 (quiz Short medyanı 866); kota quiz Short'lara gidiyor
- 2026-11-30 02:10 belgesel tarzı Reels Short'ları geri geldi (format reels, ağırlık 2.0): abone/1000 1.20 vs kurgular 0.12
- 2026-11-30 GROWTH: yeni format mini (MİNİ BELGESEL) trial 1.2: belgesel anlatımı kurgularda abone getiriyor mu?
- 2026-12-02 05:15 format kaldırıldı: yalan (2026-12-02 05:15: medyan 103 (genel 777), takılma %60)
- 2026-12-02 17:17 format kaldırıldı: kart (2026-12-02 17:17: medyan 421 (genel 859), takılma %40)
- 2026-12-03 GROWTH: yeni format gercek (GERÇEK Mİ?) trial 1.2: 7 günlük medyan yerinde sayıyor (859→~900), iddia+oylama kancası yorum/abone getiriyor mu?
- 2026-12-10 GROWTH: yakindan kanca kadrajı düzeltildi (focus): kral akbaba Short'unun ilk 2,4 sn'si boş gökyüzüydü (17 izl.); yeni format yok (7 gün medyanı 899→930)

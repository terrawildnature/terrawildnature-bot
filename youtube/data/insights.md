# YouTube büyüme raporu — 2026-12-29 22:48 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **134**, toplam izlenme 225446, video 266
- Abone değişimi: son 1 gün 2, son 7 gün 13 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **997** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.38). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 34 | 798 | 20341 |
| 2026-11-30 | 26 | 936 | 21441 |
| 2026-12-07 | 33 | 1007 | 28367 |
| 2026-12-14 | 33 | 1003 | 32228 |
| 2026-12-21 | 34 | 990 | 30886 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 3 | 1031 | %0 | %39 | 0.65 | active |
| reels | 4 | 1007 | %0 | %32 | 0.47 | active |
| docmini | 4 | 1006 | %0 | %38 | 0.49 | trial |
| tahmin | 11 | 999 | %0 | %38 | 0.09 | active |
| bilmece | 7 | 997 | %0 | %31 | 0.85 | active |
| mini | 16 | 994 | %6 | %34 | 0.54 | active |
| piksel | 5 | 990 | %0 | %34 | 0.21 | active |
| gercek | 5 | 988 | %0 | %33 | 0.00 | active |
| fragman | 3 | 959 | %0 | %31 | 0.00 | trial |
| top3 | 2 | 140 | %100 |  |  | active |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 23 | 12 | 1010 | %8 | %33 | 0.47 |  |
| 16 | 12 | 1007 | %0 | %34 | 0.44 |  |
| 19 | 13 | 999 | %0 | %35 | 0.26 |  |
| 13 | 11 | 962 | %9 | %37 | 0.45 |  |
| 11 | 12 | 956 | %8 | %36 | 0.31 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 60 | 997 | %5 | %34 | 0.38 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| sürüngen | 15 | 1007 | %0 | %37 | 0.21 |  |
| memeli | 16 | 999 | %6 | %32 | 0.60 |  |
| balık | 1 | 999 | %0 | %80 | 0.00 |  |
| kuş | 24 | 975 | %4 | %34 | 0.42 |  |
| amfibi | 3 | 974 | %0 | %36 | 0.00 |  |
| böcek/örümcek | 1 | 108 | %100 |  |  |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| soru (?) | 26 | 998 | %0 | %35 | 0.34 |  |
| ünlem (!) | 26 | 997 | %12 | %33 | 0.43 |  |
| düz | 8 | 988 | %0 | %36 | 0.37 |  |

## Süre

| Süre | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 25-34 sn | 9 | 999 | %22 | %39 | 0.00 |  |
| 45+ sn | 10 | 999 | %0 | %32 | 0.54 |  |
| 35-44 sn | 41 | 993 | %2 | %34 | 0.41 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.5), top3 (active, ağırlık 0.31), piksel (active, ağırlık 0.54), yakindan (active, ağırlık 1.17), reels (active, ağırlık 1.1), mini (active, ağırlık 1.42), gercek (active, ağırlık 0.49), docmini (trial, ağırlık 1.2), bilmece (active, ağırlık 2.0), fragman (trial, ağırlık 1.2), hizli (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-12-18T20:14 top3 230 izl. — Gri Borazankuşu: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**
- 2026-12-23T08:03 mini 108 izl. — İmparator Akrebi: Bu kara akrep mor ötesi ışıkta p — **başlık uzun**
- 2026-12-23T10:04 top3 50 izl. — Lekeli Su Samuru: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1205 izl. — reels — 16:00 — sürüngen — Bacaksız Görünen Kertenkele: Sheltopusik #shorts
- 1050 izl. — mini — 16:00 — sürüngen — Bu kertenkelenin göz kapağı yok; gözünü yalıyor! #shorts
- 1034 izl. — yakindan — 23:00 — kuş — Bu Kuş Denizde Avlanıyor Ama Uçamıyor. Adını Biliyor musun? 
- 1031 izl. — yakindan — 23:00 — sürüngen — Bu Rengarenk Yılanın Zehri Bir İnsanı Öldürebilir. Kim Bu? #
- 1019 izl. — mini — 16:00 — memeli — Hayalet Yarasa: Adı vampir ama kuş avlayan dev yarasa! #shor
- 1018 izl. — docmini — 23:00 — kuş — Bu karga düz teli büküp kanca yaptı ilk denemede! #shorts
- 1017 izl. — tahmin — 23:00 — memeli — Bu Deveden Dünyada Sadece 950 Tane Kaldı. Bil Bakalım! #shor
- 1017 izl. — tahmin — 13:00 — sürüngen — Bu Yılanın Derisi Kendine Büyük Gelmiş. Adını Biliyor musun?

## Belgeseller

Son 7 günde tüm belgesellerin izlenmesi: **124** (önceki 7 gün 58).

Gösterim/TO: YouTube'un küçük resmi kaç kez gösterdiği ve tıklanma oranı (Reporting API, 1-2 gün gecikmeli). TO %3'ün altındaysa kapak/başlık zayıf; Ort. izlenen 4 dk'nın altındaysa içerik/açılış zayıf.

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Gösterim | TO | Abone | Başlık |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-02 | 57 | 995 | 0.0 | 30 | 4.2 dk (%14) | 14 | %7.14 | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 52 | 409 | 0.2 | 29 | 6.3 dk (%21) | 113 | %2.65 | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 48 | 122 | 0.0 | 30 |  | 62 | %3.23 |  | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 45 | 333 | 0.5 | 28 |  | 149 | %4.03 |  | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 41 | 135 | 0.0 | 29 |  | 78 | %0.0 |  | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 38 | 258 | 0.0 | 29 |  | 174 | %5.17 |  | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 34 | 169 | 0.3 | 31 |  | 676 | %1.92 |  | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 31 | 161 | 0.0 | 29 |  | 2589 | %1.62 |  | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 27 | 282 | 0.3 | 27 |  | 11996 | %1.07 |  | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 24 | 361 | 2.7 | 29 | 4.4 dk (%15) | 10181 | %1.35 | 1 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |
| 2026-12-09 | 20 | 18 | 0.0 | 30 |  | 820 | %0.61 |  | Dünyanın En Uzun Göçünü Yapan Hayvanlar [5C1vnaBjHs4] |
| 2026-12-12 | 17 | 93 | 0.2 | 11 |  | 706 | %2.83 |  | Dünyanın En Garip Görünümlü Hayvanları: Bunlar Gerçek mi? [troNkjrFRkM] |
| 2026-12-16 | 13 | 27 | 0.5 | 11 |  | 880 | %1.59 |  | Türkiye'de Karşılaşabileceğiniz En Tehlikeli 10 Hayvan [kRLuEEkkwrU] |
| 2026-12-19 | 10 | 8 | 0.7 | 11 |  | 281 | %1.07 |  | Isırığı En Güçlü Hayvanlar: İnsan Kaçıncı Sırada? [a0qvy2sh8rc] |
| 2026-12-23 | 6 | 43 | 8.6 | 11 |  | 1370 | %1.17 |  | Türkiye Denizlerinde Yaşayan En Tuhaf Canlılar [A3LpDw0LqrI] |
| 2026-12-26 | 3 | 49 | 24.5 | 11 |  | 540 | %1.48 |  | Dünyanın En Zeki Hayvanları: Bir Karga Telden Kanca Yaptı [5rQvpzDDlX4] |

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
- 2026-12-21 GROWTH: yeni format bilmece (BU HAYVAN KİM?) trial 1.2: 7 gün medyanı yerinde (haftalık 1007→1007), abone +19→+13/7 gün; quiz_short.shot_rects zoom>1 kadraj hatası düzeltildi (9:16 pencere ~2 kat dardı; Gri borazankuşu top3 230 izl. kancasında baş yoktu)
- 2026-12-24 GROWTH: yeni format fragman (BELGESEL FRAGMANI) trial 1.2: 7 gün medyanı artmadı (1015→1009), abone +13→+9/7 gün; docmini başlığında özel ad küçük harf hatası düzeltildi ('türkiye'de' → 'Türkiye'de'); belgesel: docmini anlatımında belgesel çağrısı kuralı
- 2026-12-28 GROWTH: yeni format hizli (HIZLI TUR) trial 1.2: 7 gün medyanı düştü (1.011→990), izlenme oranı %33-40'ta; döngü sonu + 0. karede anlatım + ad sonda; belgesel 4.0: kRLuEEkkwrU ve a0qvy2sh8rc başlık+kapak yenilendi

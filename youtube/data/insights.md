# YouTube büyüme raporu — 2026-12-28 10:41 (TR)

Hedef (sahibi): izlenme ve abone her gün artsın. Ölçü: Short'un **48. saatteki** izlenmesi.

- Abone: **131**, toplam izlenme 219740, video 257
- Abone değişimi: son 1 gün 1, son 7 gün 12 (None = henüz yeterli ölçüm yok)

Son 60 puanlanmış Short'un 48 saat medyanı: **1000** (takılma eşiği 250).
İzlenme oranı = videonun ortalama yüzde kaçı izlendi; Abone/1000 = 1000 izlenmede gelen abone (Short ortalaması 0.31). İkisi YouTube Analytics'ten, 2-3 gün gecikmeli.

## Haftalık gidiş (48 saat medyanı)

| Hafta | Short | Medyan | Toplam |
|---|---|---|---|
| 2026-11-16 | 4 | 496 | 1960 |
| 2026-11-23 | 34 | 866 | 20504 |
| 2026-11-30 | 29 | 932 | 24029 |
| 2026-12-07 | 33 | 1007 | 28323 |
| 2026-12-14 | 33 | 1007 | 33038 |
| 2026-12-21 | 25 | 990 | 22138 |

## Formatlar

| Format | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| yakindan | 6 | 1030 | %0 | %39 | 0.33 | active |
| reels | 5 | 1007 | %0 | %32 | 0.19 | active |
| tahmin | 10 | 1004 | %0 | %39 | 0.10 | active |
| mini | 16 | 1001 | %6 | %34 | 0.52 | active |
| docmini | 3 | 999 | %0 | %43 | 0.33 | trial |
| bilmece | 5 | 997 | %0 | %34 | 0.62 | active |
| piksel | 4 | 976 | %0 | %37 | 0.26 | active |
| gercek | 6 | 972 | %0 | %33 | 0.00 | active |
| fragman | 3 | 959 | %0 | %32 | 0.00 | trial |
| top3 | 2 | 525 | %50 | %82 | 1.00 | active |

## Yükleme saati (TR)

| Saat | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 23 | 12 | 1010 | %0 | %38 | 0.42 |  |
| 16 | 12 | 1008 | %0 | %34 | 0.49 |  |
| 19 | 12 | 1004 | %0 | %36 | 0.25 |  |
| 13 | 12 | 1000 | %8 | %37 | 0.18 |  |
| 11 | 12 | 956 | %8 | %36 | 0.19 |  |

## Bir önceki Short'a uzaklık

| Ara | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| >=60 dk | 60 | 1000 | %3 | %36 | 0.31 |  |

## Canlı grubu

| Grup | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| sürüngen | 15 | 1007 | %0 | %38 | 0.25 |  |
| memeli | 21 | 1004 | %5 | %33 | 0.45 |  |
| balık | 1 | 999 | %0 | %81 | 0.00 |  |
| amfibi | 1 | 997 | %0 | %34 | 0.00 |  |
| kuş | 21 | 988 | %0 | %34 | 0.25 |  |
| böcek/örümcek | 1 | 108 | %100 |  |  |  |

## Başlık tipi

| Başlık | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| düz | 8 | 1005 | %0 | %35 | 0.25 |  |
| soru (?) | 27 | 1001 | %0 | %37 | 0.23 |  |
| ünlem (!) | 25 | 999 | %8 | %34 | 0.43 |  |

## Süre

| Süre | n | Medyan | Takılma | İzlenme oranı | Abone/1000 | Durum |
|---|---|---|---|---|---|---|
| 25-34 sn | 8 | 1004 | %12 | %40 | 0.14 |  |
| 45+ sn | 10 | 1002 | %0 | %33 | 0.41 |  |
| 35-44 sn | 42 | 998 | %2 | %36 | 0.32 |  |

## Plan (shorts.py bunu uyguluyor)

- Yükleme saatleri: 10:05, 13:05, 16:05, 19:05, 23:05, en az 60 dk ara
- Formatlar: tahmin (active, ağırlık 0.5), top3 (active, ağırlık 0.31), piksel (active, ağırlık 0.66), yakindan (active, ağırlık 1.12), reels (active, ağırlık 0.63), mini (active, ağırlık 1.68), gercek (active, ağırlık 0.47), docmini (trial, ağırlık 1.2), bilmece (active, ağırlık 1.98), fragman (trial, ağırlık 1.2), hizli (trial, ağırlık 1.2)
- Short'a çevrilmeyen canlı grupları: deniz omurgasızı
- Kaldırılanlar: kart — 2026-12-02 17:17: medyan 421 (genel 859), takılma %40, yalan — 2026-12-02 05:15: medyan 103 (genel 777), takılma %60, ipucu — 2026-11-30: 5 Short'un 4'ü 48 saatte 50 izlenmenin altında kaldı

## Az izlenenler ve olası sebep

- 2026-12-23T08:03 mini 108 izl. — İmparator Akrebi: Bu kara akrep mor ötesi ışıkta p — **başlık uzun**
- 2026-12-23T10:04 top3 50 izl. — Lekeli Su Samuru: 3 Süper Gücü Var! #shorts — **belirgin bir dış sebep yok: içerik/kapak/ilk saniyeler zayıf (kurguya bak)**

## En iyiler (ne ortak? kurgu, başlık, canlı)

- 1205 izl. — reels — 16:00 — sürüngen — Bacaksız Görünen Kertenkele: Sheltopusik #shorts
- 1050 izl. — mini — 16:00 — sürüngen — Bu kertenkelenin göz kapağı yok; gözünü yalıyor! #shorts
- 1035 izl. — yakindan — 13:00 — memeli — Bu Antilobun Dünyada 500'den Az Kaldı. Adını Biliyor musun? 
- 1034 izl. — yakindan — 23:00 — kuş — Bu Kuş Denizde Avlanıyor Ama Uçamıyor. Adını Biliyor musun? 
- 1033 izl. — mini — 19:00 — memeli — Bu fok nefesini 20 dakika tutup 550 m dalıyor! #shorts
- 1031 izl. — yakindan — 23:00 — sürüngen — Bu Rengarenk Yılanın Zehri Bir İnsanı Öldürebilir. Kim Bu? #
- 1030 izl. — yakindan — 16:00 — memeli — Bu Kemirgen Zehirli Kurbağayı Yiyor. Adını Biliyor musun? #s
- 1021 izl. — mini — 23:00 — sürüngen — Rinkhals: Bu yılan zehrini 3 metreye kadar tükürüyor! #short

## Belgeseller

Son 7 günde tüm belgesellerin izlenmesi: **92** (önceki 7 gün 74).

Gösterim/TO: YouTube'un küçük resmi kaç kez gösterdiği ve tıklanma oranı (Reporting API, 1-2 gün gecikmeli). TO %3'ün altındaysa kapak/başlık zayıf; Ort. izlenen 4 dk'nın altındaysa içerik/açılış zayıf.

| Yayın | Yaş (gün) | İzlenme | Son 7 gün/gün | Dk | Ort. izlenen | Gösterim | TO | Abone | Başlık |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-02 | 55 | 995 | 0.0 | 30 | 4.2 dk (%14) |  |  | 0 | Dünyanın En Derin Noktasında Ne Var? [lmp1aUv4dnk] |
| 2026-11-07 | 50 | 409 | 0.2 | 29 | 6.3 dk (%21) |  |  | 0 | Dünyanın En Tehlikeli 25 Hayvanı: Zirvede Kim Var? [udVYqQgMh2A] |
| 2026-11-11 | 46 | 122 | 0.0 | 30 |  |  |  |  | En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor [LMAcVytcGq4] |
| 2026-11-14 | 43 | 332 | 0.3 | 28 | 4.9 dk (%17) | 3 | %0.0 | 0 | Dünyanın En Uzun Yaşayan Hayvanı 500 Yaşını Geçti [YTeiANlbeOM] |
| 2026-11-18 | 39 | 135 | 0.0 | 29 |  |  |  |  | Basketbol Sahasından Uzun Bir Hayvan Var mı? [CZusJmHKDco] |
| 2026-11-21 | 36 | 258 | 0.0 | 29 |  | 1 | %0.0 |  | Dünyanın En Soğuk ve En Sıcak Yerlerinde Yaşayan Hayvanlar [IzTJpvAgPt8] |
| 2026-11-25 | 32 | 169 | 0.8 | 31 |  | 5 | %0.0 |  | Gece Olunca Uyanan Hayvanlar: Karanlığın Gizli Dünyası [5C4jb_IE3tQ] |
| 2026-11-28 | 29 | 161 | 0.0 | 29 |  | 2 | %0.0 |  | Yağmur Ormanının Her Katında Başka Hayvanlar Yaşıyor [cz9BV7Cdaw4] |
| 2026-12-02 | 25 | 281 | 0.2 | 27 | 4.5 dk (%17) | 2 | %0.0 | 0 | Everest'ten Daha Yükseğe Uçan Hayvanlar [OD0kAwgg9AI] |
| 2026-12-05 | 22 | 360 | 2.7 | 29 | 4.4 dk (%15) | 16 | %0.0 | 1 | Türkiye'de Yaşadığını Bilmediğiniz Vahşi Hayvanlar [d1-P_hpteEQ] |
| 2026-12-09 | 18 | 18 | 0.0 | 30 |  | 3 | %33.33 |  | Dünyanın En Uzun Göçünü Yapan Hayvanlar [5C1vnaBjHs4] |
| 2026-12-12 | 15 | 93 | 0.2 | 11 |  | 3 | %0.0 |  | Dünyanın En Garip Görünümlü Hayvanları: Bunlar Gerçek mi? [troNkjrFRkM] |
| 2026-12-16 | 11 | 27 | 0.7 | 11 |  | 410 | %1.71 |  | Türkiye'nin En Tehlikeli 10 Hayvanı: Birincisi Çok Küçük [kRLuEEkkwrU] |
| 2026-12-19 | 8 | 8 | 1.0 | 11 |  | 13 | %0.0 |  | Dünyanın En Güçlü Isırığı Hangi Hayvanda? [a0qvy2sh8rc] |
| 2026-12-23 | 4 | 43 | 10.8 | 11 |  | 320 | %1.88 |  | Türkiye Denizlerinde Yaşayan En Tuhaf Canlılar [A3LpDw0LqrI] |
| 2026-12-26 | 1 | 14 | 14.0 | 11 |  | 94 | %0.0 |  | Dünyanın En Zeki Hayvanları: Bir Karga Telden Kanca Yaptı [5rQvpzDDlX4] |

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

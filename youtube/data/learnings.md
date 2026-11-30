# YouTube öğrenme günlüğü (büyüme rutini yazar, youtube/GROWTH.md)

## 2026-11-30 (başlangıç, Claude ile sahibi)
- Durum: 81 abone (22.11: 73, artış ~1/gün; önceki 10 gün ~3,7/gün). Short medyanı Reels-kopya döneminde ~894, yeni kurgularda 48 saatte ~866 ama %25'i 250'nin altında takılıyor. Belgeseller 72-993 izlenme, her yenisi daha az.
- Sebepler: ipucu kurgusu 5'in 4'ünde 50'nin altında kaldı; deniz omurgasızı postları medyan 144 (%60 takılma); tanıtım Short'ları medyan 87. "Art arda yükleme" toplamda fark göstermedi (<60 dk 852, >=60 dk 866) ama 25-26 Kas'taki dizi yüklemeler düşük.
- Yapılan: ipucu kaldırıldı, deniz omurgasızı Short'a çevrilmiyor, tanıtımlar durdu, Shorts saatlik plan + 60 dk ara + ağırlıklı format seçimi, Belgeseller oynatma listesi, 6 saatte bir ölçüm.
- Sonra kontrol et: 7 gün sonra Short 48 saat medyanı >866 ve takılma oranı <%25 mi; abone/7 gün >7 mi.

## 2026-11-30 (YouTube Analytics bağlandı)
- Durum: Abone/1000 izlenme: Reels-kopya Short'lar **1.20** (62 video, 75 abone), yeni kurgular **0.12** (29 video, 2 abone), belgeseller **0** (7 video). İzlenme oranı medyanı: Reels-kopya %43, kurgular %38. Trafiğin %92'si Shorts akışından, %4,5'i aramadan.
- Belgeseller: 30 dakikalık videoların ortalama 3,5-6,4 dakikası izleniyor (%12-22). Kimse belgeselden abone olmamış.
- Sebepler: 22.11'de Shorts'u Reels kopyasından quiz kurgularına çevirince izlenme aynı kaldı ama abone dönüşümü 10 kat düştü — bilmece/kart tarzı izleyiciyi kanala bağlamıyor, belgesel anlatımlı Reels bağlıyor.
- Yapılan: "reels" formatı (Instagram Reels'in belgesel anlatımlı videosu) Short rotasyonuna ağırlık 2.0 ile geri döndü; yt_analyze ağırlıkları artık abone/1000'i de katıyor (0.5-2 kat).
- Sonra kontrol et: 7 gün sonra reels formatının abone/1000'i hâlâ kurguların 3 katından fazla mı; günlük abone artışı 1'in üstüne çıktı mı. Belgesel: ilk ~5 dakikada izleyici kaçıyor → GROWTH sırada belgesel uzunluğu/açılış denemesi yapmalı (ör. 12-15 dk, en çarpıcı canlı ilk 30 sn'de, açılışta "sonunda X'i göreceksin" vaadi) ve ortalama izlenen dakika/yüzdeyi karşılaştırmalı.

## 2026-11-30 (GROWTH rutini, 1. tur)
- Önceki "Sonra kontrol et": iki madde de 7 günlük; bugün eklendi, ölçüm henüz yok (abone 81, 22.11'de 73 → ~1/gün; channel.csv sadece bugünden, 7 günlük abone farkı bir sonraki turda hesaplanabilir).
- Durum: haftalık 48 saat medyanı 496 (16.11 haftası, n=4) → 880 (23.11, n=26): arttı. Abone/1000: reels 1.21 (57 Short, 75 abone), quiz kurguları toplam 2 abone / ~21.500 izlenme (≈0.1). Yani izlenme var, abone yok.
- Sebepler: düşük izlenenlerin 7'si deniz omurgasızı (zaten skip_groups) ya da ipucu (retired); 25-26 Kas'ta 3-41 dk arayla dizi yüklemeler + saat 20 (medyan 315). "Kart" 240 (Sunda kolugosu, sebep belirsiz): kart kurgusu ilk saniyede bulanık arka plan + küçülmüş kart, hareketli/büyük kanca yok — kart medyanı 662 ile ikinci en zayıf aktif format. Belgeseller: 30 dk'nın ort. 3,5-6,4 dk'sı izleniyor (%12-22), 0 abone; en düşük LMAcVytcGq4 (115 izl/18 gün) ve CZusJmHKDco (133/11 gün).
- Yapılan: (1) yeni Short formatı **mini** (MİNİ BELGESEL, trial 1.2): yakindan'ın uzaktan-yakına açılışı + postun kırmızı/beyaz başlığı ilk saniyede, sonra erkek anlatıcı postun doğrulanmış kart metinlerini 3 bölümde anlatıyor (Reels'in abone getiren belgesel tonu), isim/bölge alt yazısı, ABONE OL kartı. Yerel test: yaprak bukalemunu 32,8 sn, tokay 30,1 sn (sessiz TTS taklidiyle; speech.platform.bing.com bu ortamda engelli, gerçek ses Actions'ta). (2) refresh.json: LMAcVytcGq4 → "En Hızlı Hayvanlar Listesinde Çita İlk 5'e Giremiyor" + çita kapağı "104 KM/SA ÇİTAYA YETMEDİ"; CZusJmHKDco → "Basketbol Sahasından Uzun Bir Hayvan Var mı?" + 18 mm geko kapağı. (3) ROUTINE.md: intro'nun ilk iki cümlesi en çarpıcı rakamlı bilgi + sonu vaat eden 3. cümle.
- Sonra kontrol et: mini'nin 5 denemesinde abone/1000 > 0.5 mi (quiz kurguları ~0.1, reels 1.2) ve 48 saat medyanı ≥ 866 mı; değilse kaldır. Yenilenen 2 belgeselin günlük izlenmesi (snapshots.csv, applied_at öncesi/sonrası 7 gün) 6→12+/gün ve 12→20+/gün mü. Yeni açılış kuralıyla çıkan ilk belgeselin ort. izlenen süresi > 6 dk mı (önceki ort. 4,8 dk).

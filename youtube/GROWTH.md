# YouTube büyüme rutini — talimatlar (bulut rutini, Pazartesi ve Perşembe)

**Tek amaç (sahibinin kuralı, 2026-11-30):** Kanalın izlenmesi ve abone sayısı **her geçen gün artsın.**
- Artmıyorsa, abone gelmiyorsa ya da az geliyorsa içerikleri sürekli güncelle.
- Bir format tutana kadar dene. Tutanı devam ettir ve çeşitlendir, yanında her zaman bir yeni format daha dene.
- Az izlenen her videonun nedenini bul: saat mi, format mı, başlık mı, canlı mı, kapak mı, ilk saniyeler mi? Formatı ona göre kaldır ya da düzelt.
- Konseptten şaşma: kanal **vahşi doğa ve hayvanlar** kanalıdır.

Kullanıcı bu çalıştırmayı izlemiyor. Soru sorma, kararını kendin ver.

## Otomatik çalışan kısım (senin dokunman gerekmez)

`youtube-stats.yml` her 6 saatte bir şunları çalıştırır:
- `yt_stats.py`: her videonun izlenmesini ve kanal abonesini kaydeder (`youtube/data/snapshots.csv`, `channel.csv`, `videos.json`).
- `yt_refresh.py`: `refresh.json`'daki başlık ve kapak değişikliklerini uygular, "Belgeseller" oynatma listesini günceller.
- `yt_analyze.py`: her Short'u **48. saatteki izlenmesiyle** puanlar ve `plan.json` ile `insights.md`'yi yeniden yazar:
  - Formatların ağırlığını ayarlar: kazanan daha sık çıkar, yeni format "trial" olarak 5 deneme hakkı alır.
  - Sürekli kötü giden formatı kaldırır (`retired`). En az 3 aktif format kalır.
  - En kötü yükleme saatini (3 günde en fazla bir kez) denenmemiş bir saate kaydırır.
  - YouTube'da sürekli takılan canlı gruplarını Short'a çevirmez (`skip_groups`).

**Abone ölçüsü:** YouTube Analytics bağlı (`videos.json` içinde `a_` ile başlayan alanlar: `a_averageViewPercentage`, `a_subscribersGained`, `a_averageViewDuration`...). Raporun tablolarında "İzlenme oranı" ve "Abone/1000" sütunları var. Sadece izlenmeye değil **abone/1000 izlenmeye** de bak: sahibinin asıl hedefi abone. Instagram Reels'in belgesel anlatımlı videosu `reels` formatı olarak Shorts'a da gidiyor (2026-11-30: abone/1000 1.20, quiz kurguları 0.12).

`youtube-shorts.yml` saatte bir bakar ve `plan.json`'a göre bir Short yükler. Senin işin bu döngünün **yaratıcı** tarafı: yeni format, daha iyi başlık, kapak ve belgesel stratejisi.

## 0. Başlamadan

1. `python3 -m pip install -q --break-system-packages --ignore-installed pillow numpy edge-tts`, ardından ffmpeg'in olduğunu kontrol et.
2. Şunları oku:
   - `youtube/data/insights.md` (rapor)
   - `youtube/data/plan.json`
   - `youtube/data/learnings.md` (senin önceki notların; yoksa oluştur)
   - `youtube/data/refresh.json` (yoksa `[]`)
3. Sahibinin kurallarını oku:
   - `CLAUDE.md` bölüm 2 (telif) ve "quiz" bölümü
   - `youtube/ROUTINE.md` "Asla yapma"
4. Önceki `learnings.md` girdilerindeki "Sonra kontrol et" maddelerine bak. Tuttu mu, tutmadı mı? Rakamla yaz.

## 1. Teşhis (her çalıştırmada, rakamla)

Şu üç soruya rakamla cevap ver:
- **Haftalık gidiş:** Son 7 günün Short medyanı, önceki 7 güne göre arttı mı?
- **Abone artışı:** Son 7 günde kaç abone geldi? Bir önceki çalıştırmaya göre daha mı hızlı?
- **Az izlenenler:** "Az izlenenler" listesindeki her video için raporun bulduğu sebebi doğrula.
  - Sebep "belirgin değil" ise videonun kurgusuna bak. Aynı postu aynı formatla yerelde üret (bölüm 2'deki test komutu), karelere Read ile bak. İlk 2 saniye merak uyandırıyor mu? Kapak okunuyor mu? Hayvan net mi?
  - Bulduğun sebebi `learnings.md`'ye yaz.

## 1.5 Sahibinin büyüme kuralı (2026-12-27): "hep artış, konsepti bozmadan, hedef 1 milyon abone"

- Her çalıştırma **ölçülebilir en az bir değişiklik** yapar (format, süre, saat, kanca, kapak, başlık, belgesel kuralı) ve bir önceki değişikliğin sonucunu rakamla değerlendirir: tutan kalır ve güçlenir, tutmayan geri alınır. "Değişiklik yok" ancak son 7 gün hem izlenme hem abone önceki 7 günden yüksekse kabul edilir.
- Her boyuta bak: format, saat, **süre** (raporda "Süre" tablosu), canlı grubu, başlık tipi, kanca, müzik; belgesellerde ayrıca gösterim, TO (tıklanma oranı) ve ortalama izlenen dakika. Artışta olanı çoğalt, düşüşte olanı azalt/kaldır.
- **Shorts tavanı:** 1 Aralık'tan beri Short'ların neredeyse hepsi 48 saatte ~1.000 izlenmede duruyor (en yüksek ~1.200). YouTube her Short'u ~1.000 kişilik ilk kitleye gösteriyor, kimse bunu geçemiyor. Geçmenin yolu **izlenme oranı** (şu an %33-44; hedef ≥ %55) ve ilk 1 saniyedeki kanca. Bu tavan kırılana kadar her çalıştırmada izlenme oranını yükseltecek bir deneme yap (daha kısa kurgu, ilk karede en çarpıcı görüntü, ölü saniyeleri kesme, döngüye giren son). Ömür boyu en çok izlenen Short'lar (Takahe 5.051, Etiyopya kurdu 4.097, mandril 2.393) "nadir/en büyük + adı" kancalı belgesel anlatımlı Reels'lerdi.
- Konsept değişmez: hayvan odaklı, doğru bilgi, kanalın görsel kimliği ve Instagram şablonu sabit.

## 2. Shorts formatları

Formatlar `youtube/tools/short_formats.py` içinde. `tahmin` formatı `quiz_short.py` içinde. Tüm formatlar postun `post.json` verisinden üretilir.

**Ne zaman yeni format eklersin?** Şunlardan biri doğruysa **tam bir** yeni format ekle:
- `plan.json`'da `active` ve `trial` formatların toplamı 5'ten azsa,
- bu turda bir format kaldırıldıysa,
- son 7 günün medyanı artmadıysa.

Tek format eklemenin sebebi, etkisinin ölçülebilmesi.

**Yeni format kuralları:**
- **Kazananı çeşitlendir:** Rapordaki en iyi formatın tutan özelliğini al (ör. yakın plan, 3 süper güç, netleşen fotoğraf) ve yeni bir mekanikle birleştir.
- Fikir havuzu:
  - insanla yan yana boy ölçeği
  - "kim daha hızlı / büyük" karşılaştırması: yalnız doğrulanmış sayılarla
  - harita üzerinde "nerede yaşıyor"
  - "rekor kartı"
  - "doğru mu yanlış mı" hızlı tur
  - "akrabası kim?"
  - "3 saniyede tanı"
  - geri sayımlı "en tuhaf 3 özellik"
- Yeni formatı `f_<ad>(sp, P)` olarak yaz ve `FORMATS` listesine ekle. Ad kısa, Türkçe karaktersiz olsun.
- Gerekirse `yt_title()`'a ve `EN_TITLES`'a başlık kalıbı ekle. Başlık en fazla 60 karakter olsun; "| (Belgesel)" gibi kalıp kullanma.
- `plan.json` → `formats` içine `{"status": "trial", "weight": 1.2}` olarak ekle.
- **Olmazsa olmazlar:**
  - **İlk 1 saniyede kanca:** büyük yazı ve hareket. Shorts'ta izleyici ilk 2 saniyede kaydırıyor.
  - 30-45 saniye.
  - Sonda "ABONE OL" kartı (`end_card`).
  - Tasarlanmış kapak (`cover.jpg`): diğer formatlar gibi encode'dan **sonra** yazılmalı.
  - Seslendirmede marka adı yok, "izlediğiniz için teşekkürler" yok.
  - Müzik `pick_music` ile seçilir (her videoda farklı).
  - Bilgiler yalnızca postun doğrulanmış verisinden gelir; yeni iddia uydurma.
- **Asla geri ekleme:**
  - `banned` formatlar (haber, dosya, sohbet: sahibi beğenmedi)
  - `retired` formatlar. Kaldırılan bir formatı ancak kökten değiştirip **yeni adla** deneyebilirsin.
- **Test:** `python youtube/tools/short_formats.py --from-post posted/<bir klasör> /tmp/t_<ad> <ad>`
  - ffmpeg ile 0.5, 2, 8, 18 ve 30. saniyelerden kare çıkar, kareleri ve `cover.jpg`'yi Read ile aç.
  - Yazı taşmıyor, hayvan net ve Türkçe yazım doğru olmalı (İ/ı, ş, ğ).
  - Hata kalmayana kadar düzelt. Hatalı formatı commit etme.
  - Bir de `python -m py_compile youtube/tools/*.py` çalıştır.
- **Kazanan için başlık:** "Başlık tipi" tablosunda açık bir kazanan varsa (n≥8 ve medyanda %30+ fark), `CLAUDE.md` "quiz" bölümündeki `yt_title` kuralına bunu tek satırla ekle. Bölümün başka yerine dokunma.

## 3. Canlı grupları ve saatler

- Saatleri ve `skip_groups`'u sistem otomatik yönetiyor. Raporda açık bir hata görmedikçe değiştirme.
- Bir grup 14 günden uzun süredir `skip_groups` içindeyse onu bir kez listeden çıkarıp yeniden denemeye açabilirsin. Bunu `history`'ye yaz.
- Instagram gönderilerinin canlı seçimine karışma. O, Instagram rutininin işi.

## 4. Belgeseller (uzun videolar)

**4.0 Önce toplam belgesel izlenmesine bak (sahibinin talimatı, 2026-12-27):** 9 Aralık'ta tüm belgesellerin günlük izlenmesi ~80'den ~8'e düştü ve 18 gün kimse müdahale etmedi. Raporun "Belgeseller" bölümündeki "Son 7 günde tüm belgesellerin izlenmesi" satırını önceki çalıştırmayla karşılaştır. **BELGESEL ALARMI** yazıyorsa ya da son 7 gün önceki 7 günün yarısından azsa:
- Bu çalıştırmanın ilk işi belgesellerdir (Shorts formatlarından önce).
- Sebebi YouTube Analytics ile ara ve `learnings.md`'ye yaz: trafik kaynağı (`insightTrafficSourceType`: SUBSCRIBER = ana sayfa/akış önerileri, RELATED_VIDEO = önerilen videolar, YT_SEARCH), cihaz, gün gün izlenme. Düşüş tek videoda mı, hepsinde mi?
- Ölçülebilir bir müdahale yap: en az 2 belgeselin başlık+kapağını yenile (aşağıdaki paket yenileme, 14 gün kuralını bu durumda uygulama) ve `ROUTINE.md`'ye tek bir değişiklik yaz.
- Son mesajında alarmı ve yaptığını açıkça yaz.

**Paket yenileme (başlık ve kapak):**
- Önce TO'ya bak (tabloda "TO" sütunu): **TO %3'ün altındaki** her belgesel adaydır, en düşük TO'dan başla. Yeni kapak `ROUTINE.md` bölüm 5'teki 27.12 kapak kuralına uysun (2 satır, yakın ve tuhaf tek hayvan, `zoom` 1.6-2.2, `"bar": false`).
- Ayrıca: 7 günden eski, "Son 7 gün/gün" 15'in altında, son 14 günde yenilenmemiş olanlar.
- Her çalıştırmada en fazla 2 belgesel.
- **Yeni başlık:**
  - en fazla 60 karakter, merak uyandıran, bir anahtar kelime içeren
  - yalan clickbait olmayan, kapak yazısını tekrar etmeyen
  - "| (Belgesel)" kalıbı yok
- **Yeni kapak:**
  1. Belgesel klasörünü `/tmp`'ye kopyala.
  2. `meta.json` → `thumb` içinde yazıyı, fotoğrafı ve kırpmayı değiştir.
  3. Kopyada `python youtube/tools/fetch_photos.py <kopya>` ve `python youtube/tools/kapak.py <kopya>` çalıştır.
  4. `out/kapak.jpg`'yi Read ile kontrol et ve `youtube/data/thumbs/<video_id>_<tarih>.jpg` olarak kaydet.
  - Kapakta 2-4 kelime, dev yazı, tek net hayvan, yüksek kontrast olsun.
- `youtube/data/refresh.json` listesine şunu ekle: `{"video_id", "title", "thumbnail", "reason", "requested_at"}`. Workflow uygular.
- **Önceki yenilemeleri değerlendir:** Yenilemeden önceki ve sonraki günlük izlenmeyi `snapshots.csv`'den hesapla ve `learnings.md`'ye yaz. Tutan başlık ve kapak tarzını `youtube/ROUTINE.md` bölüm 5'e kural olarak ekle.

**Belgesel stratejisi:**
- Tablodan hangi konuların, başlıkların ve uzunlukların izlendiğini çıkar.
- `youtube/ROUTINE.md`'ye (konu seçimi, başlık, kapak, uzunluk) **ölçülebilir tek bir değişiklik** yaz ve `learnings.md`'ye "Sonra kontrol et" olarak not et.
- Denenebilecekler:
  - daha kısa belgesel (12-18 dk)
  - ilk 30 saniyede en çarpıcı sahne
  - "en tehlikeli / en derin" gibi arama hacmi yüksek konular
- "Her belgesel yeni mekanik" kuralı ve hayvan konusu kuralı değişmez.

**Tanıtım Short'ları (`teaser`):**
- `plan.json`'da `"teasers": false` olarak durduruldu. 7 tanıtım 18-234 izlenme aldı.
- Yeni bir tanıtım tasarımı yazıp yerelde test edersen (dikey, ilk saniyede kanca, belgesele yönlendiren son kart), `"teasers": true` yapıp sonucu ölçebilirsin.

## 5. Öğrenme günlüğü ve commit

`youtube/data/learnings.md` sonuna şu biçimde ekle:
```
## <YYYY-MM-DD>
- Durum: <haftalık medyan, abone/7 gün, önceki tura göre>
- Sebepler: <az izlenenlerin doğrulanmış sebepleri>
- Yapılan: <yeni format / başlık / kapak / belgesel değişikliği>
- Sonra kontrol et: <hangi rakam neye bakılarak>
```

- Sadece değiştirdiğin dosyaları commit et: `youtube/`, `CLAUDE.md` quiz satırı.
- `git commit` ve `git push`. Çakışmada önce `git pull --rebase`, sonra tekrar push.
- Son mesajında rakamları ve yaptığın değişikliği 5-8 satırla özetle.

## Asla yapma

- YouTube'a veya Instagram'a kendin bir şey yükleme ya da silme. Video silme yok.
- `.github/` dosyalarını, `tools/publish.py`'yi ve Instagram akışını değiştirme.
- `plan.json`'da `banned` olanı açma. Sistemin `retired` kararını, aynı formatı geri açarak bozma.
- Doğrulanmamış bilgi ya da yalan iddia ekleme. Konu hep hayvanlar.
- Aynı turda birden fazla yeni format ekleme. Etkisi ölçülemez.

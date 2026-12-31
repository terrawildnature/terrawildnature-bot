# Haftalık YouTube belgeseli — talimatlar (bulut rutini)

Kanal: **Terra Wild Nature Belgesel** (youtube.com/@terrawildnature-tr). Haftada **2 belgesel**, yayın **Çarşamba 20:00** ve **Cumartesi 20:00** (Türkiye). Bu rutin Pazar, Salı ve Perşembe sabahı çalışır; her video otomatik olarak sıradaki boş yayın gününe planlanır. Böylece her zaman 2 belgesel yedekte hazır bekler.

- **Sen (Claude, rutin):** Konuyu seçer, **18-22 dakikalık** senaryoyu yazar, bilgileri doğrular, telifsiz fotoğrafları seçer ve `youtube/docs/<klasör>/` altına üç dosya commit'lersin: `script.json`, `photos.json`, `meta.json`; ayrıca belgeselin mini Short'u için `youtube/doc_shorts/<klasör>/post.json` (bkz. 5.1).
- **GitHub Actions (`.github/workflows/youtube-doc.yml`):** Push gelince fotoğrafları indirir, seslendirir, videoyu 16 parçada paralel üretir, kapak/açıklama/hikâye görselini hazırlar, paketi yayımlar ve sahibine bildirim açar.

Bu görevde **Instagram işi yapma** (`CLAUDE.md`'deki gönderi/Reels adımları bu rutine ait değil). Videoyu sen üretmiyorsun, YouTube'a da sen yüklemiyorsun.

## 0. Başlamadan

1. Kurulum: `python3 -m pip install -q --break-system-packages --ignore-installed pillow numpy`
2. `youtube/docs/` içinde `meta.json` olup `status.json` olmayan klasör varsa önceki belgesel henüz üretilmemiş demektir: **yeni belgesel hazırlama**, "sırada bekleyen belgesel var: <klasör>" yazıp bitir.
   Ayrıca `youtube/docs/*/status.json` içinde `video_id` dolu ve `publish_at` zamanı **gelecekte** olan belgeselleri say: **2 veya daha fazlaysa** yedek dolu demektir, "2 belgesel yayın sırasında" yazıp bitir.
3. `youtube/published.md` dosyasını oku: önceki konular ve canlılar.

## 1. Konu ve format

**Kanalın amacı vahşi doğa ve hayvanlardır (sahibinin kesin kuralı).** Belgeselin konusu her zaman **canlılar**: bir yer, dağ, göl, mağara ya da coğrafya belgeseli **yapma**. Yer/derinlik/boyut sadece canlıları sıralamak için bir çerçevedir. Başlık, kapak ve açıklama da hayvanları öne çıkarmalı ("… yaşayan canlılar", "… hayvanlar").

**Her belgesel yeni bir konsept ve yeni bir mekanik (sahibinin kesin kuralı):** Sabit formatlar yok. Her videonun
görsel sistemi de farklı olmalı: sayaç, geri sayım, tablo, harita, turnuva, saat, ağ, bilmece… **Önce `youtube/mechanics/README.md`'yi oku.**
- `published.md`'deki `Mekanik:` satırlarında geçen hiçbir mekaniği tekrar kullanma. Ya klasördeki henüz kullanılmamış bir mekaniği
  seç ya da (tercihen) yeni bir mekanik tasarla ve `youtube/mechanics/<ad>.py` olarak yaz.
- İlham: dünyanın en çok izlenen belgesel ve hayvan kanalları (README'de liste ve fikir havuzu). Birebir kopyalama değil; fikri alıp
  kendi düzenini, renklerini, animasyonunu kur, eklemeler yap.
- **Mekanik ve tasarım konudan doğmalı (sahibinin kuralı):** video neyle ilgiliyse görsel sistem de onu anlatsın. Sahibi hız
  belgeselindeki hız göstergesini (`speed_dial`) çok beğendi: örnek budur. Ör. hız → hız göstergesi/yarış pisti; boy → cetvel ve
  ölçek dizisi; dünyanın dört bir yanı → harita turu; gece avcıları → 24 saat saati; zehir → zehir ölçeği/şişe; yaşam süresi → zaman
  çizgisi; sesler → ses dalgası/desibel ölçer; ısı/soğuk → termometre. Renk paleti, arka plan, ikonlar ve kapak da konuyu yansıtsın.
- Renk paleti, arka plan ve kapak tarzı bir öncekinden farklı olsun.
- **Müzik her videoda farklı (sahibinin kuralı):** `python youtube/tools/music.py` önceki belgesellerde kullanılmamış parçaları ruh
  haliyle listeler. Konuya uyan, hiç kullanılmamış iki parça seç (ör. gizemli konu → `mystery`, büyük göçler → `epic`/`calm`).
  `check_doc.py` daha önce kullanılmış parçayı reddeder.
- Standart katmanlar (sol sayaç `meter`, geri sayım `rank`, foto kartı) mekaniğin bir parçası olarak kullanılabilir ama video bir öncekine
  benzememeli. Sayaçsız düzende her segmentte `"depth": 0` yaz ve `journey` en az şunu içersin:
  `{"meter": false, "stats": [], "zones": [[0, 1, "-"]], "max": 1, "palette": [[0, [20, 40, 60]], [1, [20, 40, 60]]], "rays": 0, "particles": "dust", "glow": null, "range_label": "YAŞAM ALANI", "music": [...]}`.

- `published.md`'deki bir konuyu tekrar etme. Oradaki canlıları ana canlı olarak kullanma.
- Konu, Türkiye'deki izleyicinin merak edeceği ve arayacağı bir **hayvan** konusu olmalı. Fikirler (yapılmamış olanlardan seç, benzerlerini de üretebilirsin):
  - **En küçükten en büyüğe hayvanlar:** milimetrelik canlılardan mavi balinaya (boy sıralaması, `scale: log`, `direction: up`)
  - **Dünyanın en hızlı hayvanları:** yavaştan en hızlıya, km/sa (hız sıralaması, `up`)
  - **En uzun yaşayan hayvanlar:** günlerden yüzyıllara (yaşam süresi, `scale: log`, `up`)
  - **Gökyüzünde en yükseğe uçan hayvanlar:** yerden 11.000 metreye uçan kuşlar ve böcekler (yükseklik, `up`)
  - **Yerin altında yaşayan hayvanlar:** topraktan mağaraların ve madenlerin derinliklerine (derinlik, `down`)
  - **Yağmur ormanının hayvanları:** orman tabanından ağaçların tepesine, her katta yaşayan canlılar (yükseklik, `up`)
  - **En soğuktan en sıcağa:** donan kurbağalardan kaynayan sulardaki canlılara (sıcaklık, `up`)
- **Veriye bak (sahibinin hedefi: her gün daha çok izlenme ve abone):** konu seçmeden önce `youtube/data/insights.md` "Belgeseller" tablosunu ve `youtube/data/learnings.md`'yi oku. En çok izlenen belgesellerin konu/başlık tipine yakın, az izlenenlerinkinden uzak konu seç; learnings'te belgesel için yazılmış kurala (uzunluk, açılış, başlık) uy.
- **Konu kuralı (GROWTH 2026-12-03, ölçülüyor):** sıradaki **2 belgeselin** konusu bir "dünyanın en …" rekor sorusu olsun (en zehirli, en büyük, en güçlü ısırık, en tuhaf görünümlü… gibi arama hacmi yüksek bir süperlatif) ve başlık "Dünyanın En …" ile başlasın. Sebep: süperlatif konulu belgeseller 994 (en derin) ve 404 (en tehlikeli) izlenme aldı; tarif eden konular (gece, yağmur ormanı katmanları, uç sıcaklıklar, en küçükten en büyüğe) 134-237'de kaldı. Hedef: ilk 7 günde 300+ izlenme (tarif eden konuların 7. gün ortalaması ~150). *(2026-12-07: iki belgesel hazırlandı: 20261203 göç, 20261206 garip. 2026-12-14 ara sonuç: göç 4 günde 17 izlenme, garip ilk 28 saatte 41 → süperlatif başlık tek başına ilk gün çekişi getirmiyor; sonuç 7. günde kesinleşecek.)*
- **Türkiye dönüşüm kuralı (GROWTH 2026-12-14, ölçülüyor; 2026-12-07 Türkiye kuralının yerine):** belgeseller **dönüşümlü** olsun: bir Türkiye belgeseli, bir dünya belgeseli. Son yayınlanan/hazırlanan belgesel dünya konuluysa sıradaki Türkiye'de yaşayan hayvanlarla ilgili bir süperlatif konu olsun (ör. "Türkiye'nin En Büyük Yırtıcıları", "Türkiye'nin En Nadir Hayvanları", "Türkiye Denizlerinin En Tuhaf Canlıları"; `published.md`'deki önceki Türkiye belgesellerinin ana canlılarını tekrar ana canlı yapma) ve başlıkta "Türkiye" geçsin; Türkiye konuluysa sıradaki dünya konulu süperlatif olsun. Sebep: ilk ~28 saatte Türkiye belgeseli d1-P_hpteEQ 168 izlenme aldı; dünya konulu süperlatifler Everest 89, en garip 41, en uzun göç 4 (4 günde 17). Hedef: Türkiye belgesellerinin ilk 4 gün izlenmesi dünya belgesellerinin en az 2 katı (ilk ölçüm: kRLuEEkkwrU 16.12 vs a0qvy2sh8rc 19.12; snapshots.csv).
- **Fotoğraf kontrolü önce:** Konuyu kesinleştirmeden önce her aday canlı için uygun fotoğraf olup olmadığına bak (bölüm 4). En az 22 canlının iyi fotoğrafı yoksa başka konu seç.

## 2. Senaryo (`script.json`)

Aşağıdaki örnek sayaçlı bir yolculuktur (yalnız alanları göstermek için). Mekaniğin ihtiyacına göre `"mechanic"`, `journey.card`,
`journey.sub_cx`, segmentlerde ekstra alanlar (`tier`, `lat`/`lon`, `score`, `hold`…) ve yeni segment türleri ekle.

```json
{
  "title": "DAĞLARIN HAYVANLARI",
  "subtitle": "Ormandan 8.849 metreye",
  "journey": {
    "label": "YÜKSEKLİK", "unit": "m", "max": 8849, "direction": "up",
    "zones": [[0, 1000, "ORMAN"], [1000, 3000, "BULUT ORMANI"], [3000, 5000, "ALPİN"], [5000, 8000, "BUZUL"], [8000, 8849, "ÖLÜM BÖLGESİ"]],
    "stats": [
      {"name": "OKSİJEN", "x": [0, 2000, 4000, 6000, 8849], "y": [100, 79, 61, 46, 33], "style": "pct"},
      {"name": "SICAKLIK", "x": [0, 8849], "y": [25, -32], "prefix": "~", "suffix": " °C"},
      {"name": "BASINÇ", "x": [0, 8849], "y": [1013, 314], "suffix": " hPa"}],
    "palette": [[0, [90, 160, 210]], [1000, [70, 140, 200]], [3000, [50, 110, 185]], [6000, [30, 70, 150]], [8849, [12, 30, 80]]],
    "rays": 0, "particles": "snow", "glow": null,
    "music": ["Reawakening.mp3", "Investigations.mp3"]
  },
  "intro_photos": ["07_0", "15_1", "22_0", "30_0"],
  "segments": [
    {"type": "intro", "depth": 0, "text": "..."},
    {"type": "zone", "depth": 0, "name": "ORMAN KUŞAĞI", "range": "0 – 1.000 m", "text": "..."},
    {"type": "creature", "depth": 300, "name": "Bengal Kaplanı", "latin": "Panthera tigris tigris", "range": "0 – 3.000 m", "text": "..."},
    {"type": "landmark", "depth": 828, "name": "Burj Halife", "value": "828 m", "text": "..."},
    {"type": "zone", "depth": 5000, "name": "BUZUL KUŞAĞI", "range": "5.000 – 8.000 m", "music_switch": true, "text": "..."},
    {"type": "landmark", "depth": 8849, "name": "Everest Zirvesi", "value": "8.849 m", "chapter": true, "text": "..."},
    {"type": "outro", "depth": 8849, "text": "..."}
  ]
}
```

**journey** (okyanus dışındaki her konuda zorunlu):
- `label`: sayacın başlığı (DERİNLİK / YÜKSEKLİK). `unit`: "m". `max`: yolculuğun sonu. `direction`: `down` (iniş) ya da `up` (çıkış).
- `zones`: 4-6 bölge, `[başlangıç, bitiş, "KISA AD"]`, art arda ve `max`'ta biten. Ad en fazla ~14 karakter.
- `stats`: sayacın altındaki 3 değer. Her biri `x` (konum) ve `y` (değer) noktalarıyla doğrusal hesaplanır. Değerler gerçek olmalı (kaynağa bak). `style: "pct"` yüzde gösterir. `prefix`, `suffix`, `dec` (ondalık) kullanılabilir.
- `palette`: arka plan rengi, konuma göre `[konum, [R, G, B]]`. İniş: açıktan koyuya. Çıkış (gökyüzü): açık maviden koyu laciverte. Mağara/yer altı: toprak kahvesinden siyaha.
- `rays`: güneş ışınlarının görüneceği son konum (yoksa 0). `particles`: `marine` (su içi), `snow` (kar), `dust` (toz) ya da `null`. `glow`: bu konumdan sonra biyolüminesans pırıltıları (su altı konularında), yoksa `null`.
- `music`: `assets/music/library.json` kütüphanesinden iki farklı parça (dosya adı, ör. `"Majestic_Hills.mp3"`). Daha önceki bir belgeselde kullanılmamış olmalı; `python youtube/tools/music.py` ile seç. İkinci parça `music_switch: true` olan bölgede başlar; iki parçanın ruh hali birbirinden farklı olsun (ör. sakin giriş → gerilimli ikinci yarı).

**Sıralama belgeselleri** (boy, hız, yaşam süresi gibi): sayaç konumu canlının kendi değeridir ve her canlının değerleri farklıdır, bu yüzden:
- `"stats": []` yap ve her creature segmentine kendi bilgilerini ekle: `"stats": [["AĞIRLIK", "150 ton"], ["YAŞAM", "90 yıl"], ["NEREDE", "Tüm okyanuslar"]]` (3 satır, değer ≤ 16 karakter, doğrulanmış).
- Değerler çok geniş aralıktaysa (0,1 cm … 30 m) `"scale": "log"` ve `"min": <en küçük değerin altı>` ekle.
- Birim büyüyünce değişsin: `"units": [[0, "cm", 1], [100, "m", 0.01]]` (100 cm ve üstü metre gösterilir). Hız için `"unit": "km/sa"`.
- Kartta `range` yerine sıralama değeri görünsün: `"range_label": "BOY"` ve her canlıda `"range": "30 m"`.
- Zonlar sıralamanın kademeleri olur: `[[0.1, 1, "MİLİMETRİK"], [1, 10, "KÜÇÜK"], …]`.
- Landmark'lar tanıdık ölçeklerdir (bir otobüs 12 m, insan 1,7 m, bir futbol topu 22 cm).

**segments:**
- Sıra: `intro` → (zone, creature, landmark karışık) → `outro`. `depth` = yolculuktaki konum (metre). **Sadece aynı yöne ilerler** (0'dan `max`'a doğru, hiç geri gitmez).
- **Uzunluk (veriyle değişti, 2026-12-27; 04.12'deki 10-12 dk kuralının yerine):** toplam metin **13.000-16.000 karakter** (≈18-22 dakika). 26-32 segment: 3-4 zone, **15-19 creature**, 3-5 landmark. Neden: YouTube'un uzun videoyu önermesi izlenme *yüzdesine* değil izlenen *dakikaya* bakar. 30 dk'lık belgeseller ort. 4-6 dk izlendi (%14-21); 11 dk'lık belgeseller ort. 0,6-3 dk (%5-36) izlendi, yani tıklayan başına izlenen süre yarıdan aza düştü. Ölçü: ort. izlenen ≥ 4 dk (`a_averageViewDuration` ≥ 240). Açılış ve ilk canlı 30. saniye kuralları aynen geçerli; dolgu yok, her canlı çarpıcı olsun.
  - intro ≤300 karakter (bkz. "İlk canlı 30. saniyede kuralı"): kanca, vaat, bugün nereye gideceğimiz.
  - **Açılış kuralı (GROWTH 2026-11-30, ölçülüyor):** intro'nun **ilk iki cümlesi** belgeseldeki en çarpıcı, doğrulanmış tek bilgiyi rakamla versin (genel giriş cümlesi yok), üçüncü cümle sonu vaat etsin ama vermesin ("Listenin zirvesindeki canlıyı görünce şaşıracaksınız" gibi). `intro_photos`'un ilk fotoğrafı o çarpıcı bilginin canlısı olsun. Hedef: ortalama izlenen süre 4,8 dk'dan (son 7 belgeselin ortalaması, %16) 6 dk üstüne.
  - **İlk canlı 30. saniyede kuralı (GROWTH 2026-12-17, ölçülüyor; intro ve ilk zone uzunluğunu geçersiz kılar):** ilk `creature` segmenti videonun en geç ~30. saniyesinde başlasın: intro **en fazla 300 karakter** (açılış kuralının 3 cümlesi + tek kısa yön cümlesi; "göstergeyi takip edin" gibi açıklamalar yok), ilk creature'dan önce **landmark yok**, ilk zone **en fazla 150 karakter** (zone'un geri kalan bilgisi sonraki zone'lara/landmark'lara). Sebep: ilk 10-12 dk'lık belgesel troNkjrFRkM (en garip) ort. **52 sn** izlendi (%7,7); açılışında intro 506 + landmark 234 + zone 232 karakterle ilk hayvan segmenti ~80. saniyede başlıyordu, yani izleyicinin çoğu ilk hayvana gelmeden çıktı. Türkiye tehlikeli belgeselinde de intro 488 + zone 358 (~70 sn). Hedef: kuraldan sonraki ilk 2 belgeselde ort. izlenen süre ≥ 2 dk ve ≥ %18 (`videos.json` → `a_averageViewDuration`, `a_averageViewPercentage`).
  - zone 300-450: bölgenin koşulları (sıcaklık, ışık, oksijen, basınç…).
  - creature 400-650: en şaşırtıcı bilgiyle başla, sonra yaşam alanı, beslenme, rekorlar. `range`: canlının yaşadığı aralık ("0 – 3.000 m") ya da kısa bir yer adı.
  - landmark 150-250: ölçek karşılaştırması ("Burj Halife'nin tepesi tam burada"). En önemli 1-2 tanesine `"chapter": true` (bölüm listesine girer).
  - **Orta abone çağrısı kuralı (GROWTH 2026-12-10, ölçülüyor):** **ikinci creature** segmentinin metni (≈2-3. dakika) tek bir kısa abone cümlesiyle bitsin, cümle sıradakini merakla bağlasın: "Listenin devamı daha da şaşırtıcı; bu tür belgeselleri kaçırmamak için kanala abone olabilirsiniz." gibi. Başka yerde abone çağrısı yok (outro hariç), marka adı yok. Sebep: 10 belgeselin ort. izlenen süresi 3,5-6,3 dk (%12-21); outro'daki tek abone çağrısını izleyicilerin %15'inden azı duyuyor ve 10 belgesel toplam ~3.100 izlenmede 2 abone kazandı (0,65/1000; Short'lar 0,42-1,0). Hedef: kuraldan sonraki 3 belgeselde abone/1000 izlenme ≥ 2 (`videos.json` → `a_subscribersGained` / `a_views`).
  - outro ~400: kısa özet, en şaşırtıcı son bilgi, "Bu yolculuğu beğendiyseniz kanala abone olmayı ve videoyu beğenmeyi unutmayın. Bir sonraki belgeselde görüşmek üzere." **"Terra Wild Nature'ı izlediğiniz için teşekkürler" deme** (sahibi bunu istemedi).
- **Seslendirme kuralları** (metni yapay ses okuyacak): Sayıları yazıyla yaz ("sekiz bin sekiz yüz kırk dokuz metre", "üç yüz milyon"). Kısaltma, parantez, eğik çizgi, madde işareti kullanma. Kısa ve akıcı cümleler, belgesel anlatıcısı tonu, "biz" dili ("şimdi biraz daha yükseliyoruz").
- `name`: Türkçe adı (Türkçe yaygın adı yoksa anlaşılır bir Türkçe ad + `latin`). `latin`: bilimsel ad.
- `intro_photos` (isteğe bağlı): açılışta ilk 4'ü tam ekran gösterilir, en çarpıcı fotoğrafları seç. Verilmezse otomatik seçilir.

## 3. Bilgiler (doğruluk — çok önemli)

- Her canlı için en az İngilizce Wikipedia sayfasını oku (WebFetch `https://en.wikipedia.org/wiki/<Bilimsel_ad>`, olmazsa `curl`). Metindeki her sayı ve iddia orada (ya da başka güvenilir kaynakta: IUCN, Britannica, NOAA, üniversite/müze) geçmeli. **Canlının yaşadığı yükseklik/derinlik** de doğrulanmalı; canlıyı gerçekten bulunduğu seviyeye koy.
- Landmark yükseklikleri ve bölge değerleri (sıcaklık, oksijen, basınç) de doğrulanmalı.
- Emin olmadığın bilgiyi yazma, abartma. Kaynaklara erişemiyorsan belgesel üretme ve bunu son mesajında açıkça yaz.

## 4. Fotoğraflar (`photos.json`) — telif kuralları

Instagram'daki kuralların aynısı (`CLAUDE.md` bölüm 2): önce kamu malı / CC0, sonra CC BY, CC BY-SA. **Asla** NC, ND, lisansı belirsiz, filigranlı fotoğraf kullanma. Ayrıca belgeselde:
- **Çizim, gravür, müze örneği, doldurulmuş ya da ölü hayvan kullanma.** Bir canlının sadece böyle görselleri varsa o canlıyı seçme.
- Her creature için **2-3** farklı fotoğraf, her landmark için 1-2 (landmark'ta fotoğraf yoksa ekranda büyük rakam gösterilir, sorun değil). Zone ve intro/outro segmentlerine fotoğraf verme.
- Arama: `python tools/commons.py search "<bilimsel ad>"` ve `python tools/commons.py inat "<bilimsel ad>"`. Commons 429 verirse iNaturalist'e geç.
- İndir ve **Read ile gözle kontrol et:** `python tools/commons.py download "<File:... ya da iNat adresi>" youtube/docs/<klasör>/photos/<NN>_<k>.jpg`. Doğru canlı mı, net mi, hayvan kadrajın ortasında mı? Yatay fotoğrafları tercih et (video 16:9).
- Dosya adı: `<segment no, iki hane>_<sıra>.jpg` (ör. 7. segmentin ikinci fotoğrafı `07_1.jpg`).
- `photos.json` (anahtar = segment no):
```json
{
  "07": [
    {"file": "07_0.jpg", "src": "File:Bengal tiger in Ranthambhore.jpg", "source": "Wikimedia Commons", "license": "CC BY-SA 4.0", "author": "Ad Soyad"},
    {"file": "07_1.jpg", "src": "https://inaturalist-open-data.s3.amazonaws.com/photos/123/original.jpg", "source": "iNaturalist", "license": "CC0", "author": "kullanıcı"}
  ]
}
```
  `src`: Commons dosya adı ya da iNaturalist adresi (Actions buradan yeniden indirir). `author`: **indirme çıktısındaki tam ad** (arama satırındaki kısaltılmış hali değil), `license` aynen.
- Fotoğraf dosyalarını commit'leme (`.gitignore` engeller); depoya sadece üç JSON girer.

## 5. Başlık, kapak, açıklama (`meta.json`)

```json
{
  "title": "Yükseldikçe Hayatta Kalmak Zorlaşıyor: Dağların Hayvanları",
  "description": "Himalayaların eteklerindeki ormanlardan 8.849 metreye, her yükseklikte hayatta kalmayı başaran hayvanlarla tanışıyoruz. ... (2-4 cümle, anahtar kelimeler doğal geçsin)",
  "sources": "İngilizce Wikipedia, Britannica, National Geographic ve ilgili bilimsel yayınlar.",
  "hashtags": ["#belgesel", "#hayvanlar", "#vahşiyaşam", "#doğa", "#terrawildnature"],
  "tags": ["belgesel", "hayvan belgeseli", "dağ hayvanları", "kar leoparı", "himalaya hayvanları", "vahşi yaşam", "türkçe belgesel", "doğa belgeseli"],
  "thumb": {"lines": ["8.849 METRE", "YUKARIDA", "KİM YAŞIYOR?"], "photo": "21_0", "cx": 0.6, "cy": 0.45, "zoom": 1.0},
  "story": {"lines": ["DAĞLARIN", "HAYVANLARI"], "info": "8.849 metre · 5 bölge · 26 canlı"}
}
```
- **Başlık** (sahibinin kuralı): profesyonel YouTuber tarzı, **kısa (≤60 karakter), merak uyandıran**, duygusal. Bir arama kelimesi içersin (konu adı). `|`, "(Belgesel)" ve "0'dan X metreye" gibi tarif eden kalıplar **yok**. Kapak yazısını tekrar etme, onu tamamlasın. Yalan vaat (clickbait) yok. Başlıkta mutlaka hayvan/canlı vurgusu olsun. Örnekler: "Okyanusun Dibine İndikçe Canlılar Daha da Tuhaflaşıyor", "Işığın Hiç Ulaşmadığı Yerde Yaşayan Canlılar".
- **Kapak** (`thumb`, veriyle değişti 2026-12-27): **2 satır**, satır başına ≤10 karakter, büyük harf; 1. satır sarı (rakam ya da en şaşırtıcı söz), 2. satır beyaz kısa soru. `"bar": false` (ilerleme çubuğu yok). `photo`: **tuhaf görünümlü, yüzü/gözü net tek bir hayvan**; `zoom` 1.6-2.2 ve `cx`/`cy` hayvanın **gözünde**, hayvan sağ yarıyı doldursun. Uzaktan çekilmiş küçük hayvan (uçan kuş, manzara) **yasak**. Neden: TO (tıklanma oranı) en yüksek kapaklar yakın, tuhaf hayvanlıydı (okyanus dibi balığı %2,8, yarasa balığı %2,8); en düşüğü uzakta küçük uçan kuş (%0,6). Kanal TO'su %0,6-2,8, hedef ≥ %4.
- **Başlıkta somut sahne kuralı (GROWTH 2026-12-31, ölçülüyor):** başlık `<süperlatif konu>: <belgeseldeki somut bir sahne>` kalıbında olsun; 2. kısım adı geçen bir hayvan + doğrulanmış bir eylem/rakam (ör. "Dünyanın En Zeki Hayvanları: Bir Karga Telden Kanca Yaptı"). "Bunları Hiç Gördünüz mü?", "Hangisi?" gibi genel soru ya da yalnız konu adı **yok**. Sebep: 09.12'den beri en iyi ilk 4 günü somut sahneli 5rQvpzDDlX4 aldı (61 izlenme, ~15/gün, kendi docmini'sinin %6'sı); genel başlıklı A3LpDw0LqrI 4 günde 42, kRLuEEkkwrU 25, a0qvy2sh8rc 7. Hedef: bu kuralla çıkan ilk 2 belgeselin her biri ilk 4 günde ≥ 60 izlenme ve TO ≥ %2 (Qx84TjSo2l8 genel başlıklı karşılaştırma).
- **Kapakta rakam kuralı (GROWTH 2026-12-28, ölçülüyor):** kapağın 1. (sarı) satırı **her zaman belgeselde geçen doğrulanmış bir rakam + birim** olsun (ör. `1.343 KİLO`, `5.100 METRE`, `10 HAYVAN`), 2. satır kısa soru. Sebep: TO'su ölçülebilen belgesellerin hepsi %3'ün altında (kRLuEEkkwrU %1,71, A3LpDw0LqrI %1,88) ve rakamsız; Shorts'ta en iyi kancalar rakamlıydı. Hedef: bu kuralla çıkan ilk 2 belgeselin ilk 7 gün TO'su ≥ %3 (insights.md "TO" sütunu).
- `story.lines`: Instagram hikâyesi için 2-3 kısa satır (≤11 karakter).
- `teaser` (zorunlu): `{"seg": <segment no>, "title": "<başlık>"}`. Belgesel yayına girdiği anda, o canlının bölümünden kesilen ~50 sn'lik
  dikey bir tanıtım Shorts'u da yayınlanır ve belgesele bağlantı verir (`youtube/tools/teaser.py`, otomatik). En merak uyandıran
  canlıyı seç ama sonu (1. sıra, en derin nokta, kazanan) verme. Başlık ≤60 karakter, merak uyandıran, metindeki doğrulanmış bir bilgiye dayanır.
- Açıklamanın geri kalanı (bölümler, görsel kaynakları, müzik) otomatik eklenir.

### 5.1 Belgeselin mini Short'u (`youtube/doc_shorts/<klasör>/post.json`, zorunlu, 2026-12-04)
Eski tanıtım Short'ları (belgeselden kesilen yatay bölüm) ortalama 87 izlenmede kaldı; "mini belgesel" Short'ları ~1.000. Bu yüzden her belgeselin en çarpıcı canlısı için **Instagram gönderisiyle aynı şemada** (`CLAUDE.md` 4. bölüm: `name`, `group`, `title` 3 satır, `card_title`, `card_top` 2, `card_bottom` 3, `right` 5 satır, `loc`, `photos` cover/top/inner, `credits`, `caption`) bir `post.json` yaz ve ek olarak `"doc": "<belgesel klasörü>"` alanını koy. Klasör adı belgesel klasörüyle aynı.
- Belgesel yayına girdiği gün Shorts sistemi bunu "mini" formatında (erkek anlatıcı, başlık ilk saniyede) üretir, açıklamanın ilk satırına belgesel bağlantısını koyar (`youtube/tools/shorts.py`, otomatik). Sen video üretmiyorsun.
- Bilgiler belgeseldeki doğrulanmış metinden; sonu (1. sıra, kazanan) verme. `title` kırmızı/beyaz kalıbı ve rakamlı kanca (CLAUDE.md). `caption`'ın ilk paragrafı 1-2 cümlelik özet, sonra 📷 satırları (her fotoğraf: yazar, lisans) ve `#hayvanlar #<canlı>` etiketleri.
- `credits` başlıkları `File:...`, doğrudan indirme URL'si ya da `iNaturalist <foto numarası>` olmalı (fotoğraflar oradan yeniden indirilir). Fotoğraflar belgeselin `photos.json`'undakilerden seçilebilir; lisans kuralları aynı. 3 farklı fotoğraf tercih et (cover, top, inner); yoksa aynı fotoğraf farklı kırpma ile.
- **Belgesel çağrısı kuralı (GROWTH 2026-12-24, ölçülüyor):** mini Short `right` satırlarını sesli okuyor, açıklamadaki bağlantı ise Shorts'ta tıklanmıyor. Bu yüzden `right`'ın **son 2 satırı** belgeseli adıyla anan tek bir cümle olsun, sonu vermeden (ör. `"Tam belgeseli kanalımızda:", "Dünyanın En Zeki Hayvanları."`; satır başına ≤29 karakter, başlık sığmazsa kısalt). İlk 3 satır yine yaşam alanı ve doğrulanmış bilgi. Sebep: docmini Short'ları ~1.000 izleniyor ama belgesellere geçen çok az: boynuzlu engerek docmini 1.052 → kRLuEEkkwrU 4 günde ~23 (%2,2), dev panda docmini 997 → a0qvy2sh8rc 4 günde 5 (%0,5). Hedef: bu kuralla çıkan ilk 2 belgeselin ilk 4 gün izlenmesi, kendi docmini Short'unun 48. saat izlenmesinin **≥%5**'i (snapshots.csv).
- Kontrol: `python -c "import json;p=json.load(open('youtube/doc_shorts/<klasör>/post.json',encoding='utf-8'));assert p['doc'] and len(p['title'])==3 and len(p['card_top'])==2 and len(p['card_bottom'])==3 and len(p['right'])==5"`
- **İngilizce (zorunlu):** Aynı video İngilizce başlık, açıklama ve altyazıyla da sunuluyor (ses Türkçe kalır). `meta.json`'a
  `"en": {"title": "...", "description": "...", "sources": "English Wikipedia, ..."}` ekle: başlık Türkçenin doğal, merak uyandıran
  İngilizce karşılığı (≤60 karakter, birebir çeviri şart değil), açıklama 2-4 cümle. `script.json`'da **her segmente** `"text_en"`
  (metnin akıcı İngilizce çevirisi, aynı bilgiler, sayılar rakamla yazılabilir) ve adı olan her segmente `"name_en"` (hayvanın yaygın
  İngilizce adı) ekle; zone'larda `range`, landmark'larda `value` Türkçe ise `range_en` / `value_en` da ekle.

## 6. Kontrol ve commit

1. Klasör: `youtube/docs/<YYYYMMDD>_<konu>` (tarih = bugün, konu küçük harf ve Türkçe karaktersiz, ör. `20261110_everest`).
2. `python youtube/tools/fetch_photos.py youtube/docs/<klasör>` (eksik indirmeleri tamamlar), sonra `python youtube/tools/check_doc.py youtube/docs/<klasör>`. Hata varsa düzelt ve tekrar çalıştır. **OK görmeden commit'leme.**
3. `python youtube/tools/doc_render.py youtube/docs/<klasör> --preview` çalıştır ve `out/preview.jpg`'yi Read ile aç (gerekirse `--stills <saniye>,…` ile tek tek kareler). Mekanik doğru çalışıyor mu, yazılar taşıyor mu, hayvanlar görünüyor mu, video bir öncekinden gerçekten farklı görünüyor mu? Sorun varsa mekaniği/senaryoyu düzelt ve tekrar bak. Hata (traceback) varsa düzeltmeden commit'leme: render bulutta 16 parçada aynı kodla çalışacak.
4. `python youtube/tools/kapak.py youtube/docs/<klasör>` çalıştır ve `out/kapak.jpg`'yi Read ile aç. Yazı okunaklı mı, hayvan görünüyor mu? Değilse `thumb` ayarlarını değiştir.
5. `youtube/published.md` sonuna yeni bölüm ekle: `## <tarih> · <başlık>`, `Mekanik: <ad> (<klasör>) — <bir cümle: ekranda ne oluyor>` ve `Canlılar: Ad (bilimsel ad), ...`.
6. `git add youtube/docs/<klasör>/script.json youtube/docs/<klasör>/photos.json youtube/docs/<klasör>/meta.json youtube/doc_shorts/<klasör>/post.json youtube/published.md youtube/mechanics/ && git commit -m "Belgesel: <başlık>" && git push` (çakışmada `git pull --rebase` ve tekrar push).
7. Son mesajında konuyu, mekaniği, başlığı, canlı sayısını, toplam karakteri ve fotoğraf sorunlarını kısaca yaz.

## Asla yapma

- YouTube'a ya da Instagram'a doğrudan bir şey yükleme. `youtube/tools/yt_upload.py`'yi çalıştırma.
- `youtube/tools/`, `youtube/assets/`, `tools/`, `assets/`, `.github/` dosyalarını değiştirme. Bir hata bulursan son mesajında açıkla. Kod yazabileceğin tek yer `youtube/mechanics/` (yeni dosya); daha önce kullanılmış mekanik dosyalarını değiştirme.
- Daha önce üretilmiş belgesel klasörlerini (`status.json` olanlar) değiştirme.

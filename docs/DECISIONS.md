# Kararlar

Sitenin nasıl ve neden böyle kurulduğunun kaydı, tarih sırasıyla. "Faz" başlıkları ilk kurulum planının aşamalarıdır (plan tamamlandı ve kaldırıldı; git geçmişinde duruyor).

## Faz 0 — 2026-09-26

| Konu | Karar | Not |
|---|---|---|
| Site dili | **A) Sadece Türkçe** | İngilizce ileride eklenebilir |
| Barındırma | **A) Django, Vercel Function olarak** | Sıfır yapılandırma; soğuk başlatma sorun olursa B'ye (statik dışa aktarma) geçilebilir |
| CSS | **A) Elle yazılmış sade CSS** | CSS değişkenleri, build adımı yok |
| İstatistik | **A) Yok** | Gerekirse Vercel Web Analytics sonradan eklenir |
| GitHub reposu | **A) Public** | Kişisel hesap: `bayramcan17` |
| Fotoğraf | **Yok** | Yerine şık bir "BCE" monogram/logo tasarlanacak |

## Doğrulanan bilgiler

- Ad soyad: **Bayram Can Erten**
- GitHub: https://github.com/bayramcan17
- Instagram: https://instagram.com/bayramcanerten
- Tenis Asistanı web: https://tenisasistani.com
- Tenis Asistanı App Store: https://apps.apple.com/us/app/tenis-asistan%C4%B1/id6791199819
- Tenis Asistanı logosu: `~/Desktop/TennisAssistantWeb/static/img/icon-512.png` (iOS: `AppIcon.appiconset/icon-1024.png`)
- Assos Kadırga Otel web: https://assoskadirgaotel.com — Instagram: `@assoskadirgaotel` (kullanıcı doğruladı)
- Assos Kadırga Otel logosu: `~/Desktop/otel-panel/public/logo.png`
- Erten Yapı Market: Google Maps — https://share.google/aZjqFMAuBJ10gNIUq
- otel-panel ekran görüntüleri: eklenecek (kullanıcıya göre yalnızca sayısal veri içeriyor; yine de yayından önce kişisel veri kontrolü yapılacak)

## Faz 1 — 2026-09-26

- Django **5.2 LTS** (6.1 güncel sürüm ama LTS değil). Bağımlılık yalnızca `requirements.txt`'teki Django.
- WhiteNoise eklenmedi: yerelde `DEBUG=True` ile Django statik dosyaları kendisi sunuyor, üretimde Vercel CDN sunuyor.
- CSRF middleware yok (formsuz, çerezsiz site); `security.W003` gerekçesiyle susturuldu.
- `SECURE_SSL_REDIRECT = not DEBUG`. HSTS Faz 6'da açılacak.
- otel-panel ekran görüntülerinde tutarlar, firma adları, açıklamalar ve panel adresi gizlendi.

## Faz 2 — 2026-09-26

- Görsel yön: **B) Ege esintili**. Deniz mavisi (`#24557a`, otel logosundaki ton) ve kum tonları, yumuşak köşeler, hero altında dalga motifi.
- Monogram: "BCE" harfleri, deniz mavisi daire içinde iki dalga çizgisiyle (satır içi SVG).
- Font: başlıklarda tek web fontu **Fraunces** (Google Fonts), gövde metni sistem fontu.
- Açık/koyu tema `prefers-color-scheme` ile; renkler `:root`'ta CSS değişkeni. Logolar koyu temada da açık renkli bir zeminde durur.
- İkonlar satır içi SVG (`core/templates/core/partials/icon.html`). Sayfada JavaScript yok.

## Faz 3 — 2026-09-26

- Metinler onaylandı. Kaynaklar: Tenis Asistanı kendi sitesi, otel bilgisi kullanıcı + assoskadirgaotel.com, otel-panel özellikleri ekran görüntüleri.
- Kullanıcı metin/içerik ifadelerinde karar yetkisini verdi; bundan sonra metin taslakları için ayrıca onay istenmeyecek (yalnızca verilen bilgilere dayanılacak).

## Faz 4 — 2026-09-26

- SEO: title, description, canonical, Open Graph + Twitter kartı, JSON-LD `Person`, `robots.txt`, `sitemap.xml`. 404 sayfası `noindex`.
- OG görseli `core/img/og.jpg` (1200×630, JPEG ~46 KB). Favicon seti: SVG, 32 px PNG, `.ico`, apple-touch-icon, 192/512 manifest ikonları. `/favicon.ico` statik dosyaya yönlenir.
- Performans: Google Fonts stili render'ı bloklamadan yüklenir (`media="print"` + `onload`, JS kapalıysa `<noscript>`). otel-panel ekran görüntülerinin 800 px küçük sürümleri `srcset` ile sunulur.
- Lighthouse (yerel, üretim ayarları): mobil ve masaüstü 100/100/100/100. Metin sıkıştırma ve uzun önbellek uyarıları yerel sunucudan; Vercel'de doğrulanacak (Faz 5).
- Google Fonts yerine fontu kendi sunucumuzda barındırmak ileride düşünülebilir (gizlilik: ziyaretçi IP'si Google'a gitmez).

## Faz 5 — 2026-09-26

- Vercel projesi: `bayramcanerten` (hesap: bayramcan17s-projects), Vercel CLI 54.21 ile yayınlandı. Adres: https://bayramcanerten.vercel.app
- `SECRET_KEY` Vercel'de Production ve Preview için ayrı ayrı, "sensitive" olarak üretildi; hiçbir dosyada yok. `DEBUG` tanımlı değil (varsayılan `False`).
- Canlıda: brotli sıkıştırma açık, güvenlik başlıkları geliyor, http → https yönlendirmesi çalışıyor. Lighthouse (canlı): mobil ve masaüstü 100/100/100/100.
- Statik dosyalar `max-age=0, must-revalidate` ile sunuluyor (Vercel varsayılanı). Dosya adları hash'li olmadığı için uzun önbellek bilerek açılmadı.
- GitHub: https://github.com/bayramcan17/bayramcanerten (public), Vercel projesine bağlı; `main`'e her push production'a otomatik yayın (doğrulandı: 14bf9a7).
- Fonksiyon bölgesi `vercel.json` ile **fra1 (Frankfurt)**; varsayılan iad1 (ABD) Türkiye'ye uzaktı.
- Not: `~/.config` klasörü root'a aitti; `gh` giriş bilgisini yazamıyordu. Kullanıcı `sudo chown` ile düzeltti.

## Faz 6 — 2026-09-26

- DNS: **A) GoDaddy'de kalır**. Ana adres: **A) bayramcanerten.com**, `www` → 308 ile ana adrese.
- GoDaddy kayıtları: `A @ 216.198.79.1`, `CNAME www 26626799dda9cd4c.vercel-dns-017.com` (Vercel API'nin önerdiği değerler). Park sayfası A kaydı kaldırıldı. `_dmarc` ve `_domainconnect` GoDaddy varsayılanı olarak duruyor.
- SSL: Let's Encrypt, Vercel otomatik yeniliyor.
- HSTS: Vercel özel domainde zaten `max-age=63072000` gönderiyor; Django'da aynı değer. `includeSubDomains` ve `preload` yok.

## Faz 7 — atlandı

- Kişisel e-posta şimdilik kurulmadı (kullanıcı kararı). Kurulursa DNS GoDaddy'de olduğu için MX/TXT kayıtları oraya eklenir.

## Faz 8 — 2026-09-26

- README bakım kılavuzu: yerelde çalıştırma, proje/işletme ekleme (örnekli), görsel ekleme (boyutlar, WebP, KVKK), yayın akışı, Google Play rozeti güncelleme, DNS kayıtları.
- Yeni rozet türü `googleplay` (linkli rozetlerle aynı görünüm) Google Play yayınlanınca kullanılacak.

## Animasyonlar ve modern teknikler — 2026-09-30

Kullanıcı isteği: site "tek düze", daha canlı ve güncel teknikler. Harici kütüphane **eklenmedi**; yalnızca tarayıcıların yerleşik özellikleri:

- **Scroll-driven animations** (`animation-timeline: scroll()/view()`): kartların belirmesi, başlık çizgisi, teknoloji etiketleri, üstte ilerleme çubuğu, menünün cama dönüşmesi, hero'nun kaydırınca batması. Desteklemeyen tarayıcıda içerik olduğu gibi görünür.
- **View Transitions API**: tema değişiminde düğmeden yayılan daire; ekran görüntüsünün büyüyerek pencereye dönüşmesi.
- **`light-dark()` + `color-scheme`**: tüm renkler tek tanımda; tema düğmesi yalnızca `color-scheme`'i değiştirir. Seçim `localStorage`'da (kişisel tercih).
- **`@property`**: isim üzerinde gezen ışık parlaması. **`@starting-style`** + `<dialog>`: pencere açılış animasyonu.
- Diğer: hareketli dalgalar (SVG, `translate`), su üstünde parıltılar, güneş/ay, imleci takip eden ışık ve kartlarda hafif 3B eğim (yalnızca fareli cihazlarda), `text-wrap: balance/pretty`, `color-mix()`.
- Proje kartlarına **teknoloji etiketleri** eklendi (projelerin kendi kodundan doğrulandı).
- Erişilebilirlik: tüm hareketler `prefers-reduced-motion: no-preference` içinde; JS kapalıyken site eksiksiz (tema düğmesi gizli kalır, ekran görüntüsü linki yeni sekmede açılır).
- `@view-transition { navigation: auto }` denendi ve **kaldırıldı**: Chrome'da ilk boyamayı geciktirip mobil Lighthouse performansını 87'ye düşürüyordu; sitede tek sayfa geçişi (404 → ana sayfa) olduğu için değmez.
- Hero girişi opacity 0'dan başlamaz (monogram küçükten büyür, isim bulanıktan netleşir); aksi halde en büyük öğe (LCP) geç sayılıyordu.
- Lighthouse (yerel, üretim ayarları): mobil ve masaüstü 100/100/100/100, CLS 0.

## Clutchly sayfaları — 2026-10-13

- `/clutchly`, `/clutchly/privacy`, `/clutchly/support` eklendi (App Store gizlilik/destek/pazarlama adresleri). Metinler `Clutchly/docs/web/clutchly-site.md` belgesinden birebir; bir betikle tüm metinlerin belgeyle aynı olduğu doğrulandı.
- **Dil:** sitede i18n yoktu; adresler sabit kalsın diye `?lang=tr|en`, yoksa `Accept-Language`, yoksa İngilizce. Görünür TR/EN düğmesi, `hreflang` alternatifleri, `Vary: Accept-Language`. Çerez yok.
- **Üçüncü taraf yok:** bu sayfalarda Google Fonts yüklenmez (sistem fontu, iOS uygulamasıyla da uyumlu); analiz/takip betiği yok. Testle korunuyor.
- **Görünüm:** sitenin bileşenleri, uygulamanın kimliğiyle (gece moru + turuncu). Telefon çerçevesinde ekran görüntüleri, kaydırmalı galeri, Ücretsiz/Pro kartları, gizlilikte içindekiler, destekte açılır SSS.
- **App Store:** henüz yayında değil (id6821973888 → 404); rozet "Yakında / Coming soon". `COMMON["app_store"]["live"]` ile açılır.
- NBA/takım logosu ve oyuncu fotoğrafı yok (App Store 5.2.1); ekran görüntüleri kontrol edildi, yalnızca kısaltmalar ve baş harfler var.
- Logo henüz yok; "C" harfli geçici ikon.
- Belge sayfalarında (gizlilik, destek) belirme animasyonu saydamlık kullanmaz: metin her an tam okunur kalır.
- **Logo (2026-10-13):** kullanıcının gönderdiği 1254 px ikon kaynak alındı; görselin tamamı kullanılıyor ve iOS gibi %22,5 köşe yuvarlaklığıyla gösteriliyor (iPhone'daki görünümün aynısı). Clutchly sayfalarının favicon'u ve ana ekran ikonu da bu logo.
- **App Store (2026-11-14):** Clutchly yayında. Bölgesiz `https://apps.apple.com/app/id6821973888` kullanılıyor (ziyaretçiyi kendi mağazasına yönlendiriyor). Clutchly sayfalarına Safari Smart App Banner (`apple-itunes-app`), JSON-LD'ye `installUrl` eklendi; ana sayfa kartındaki rozet de linkli.
- **App Store linkleri (2026-11-14):** ülkesiz `/app/id…` linki kullanıcıyı İngilizce mağazaya götürüyordu. Ana sayfadaki rozetler (Clutchly, Tenis Asistanı) `apps.apple.com/tr/app/id…?l=tr` (Türkiye mağazası, Türkçe); Clutchly sayfalarında Türkçe sayfa → aynı Türkçe link, İngilizce sayfa → `apps.apple.com/us/app/id…`. JSON-LD `installUrl` de sayfa diline göre.
- **İngilizce başlık (2026-11-14):** kullanıcı isteğiyle App Store adıyla aynı yapıldı: "Clutchly: Basketball Alarm" (belgede "Basketball Alerts" yazıyordu). Türkçe başlık zaten App Store'daki adla aynı: "Clutchly: Basketbol Maç Takibi".

## Orbit Shift sayfaları — 2026-11-14

- `/orbit-shift`, `/orbit-shift/privacy`, `/orbit-shift/support` eklendi; ana sayfada ilk proje kartı. Metinler oyunun web kitinden (`OrbitShift/docs/web/`) birebir; bir betikle tüm cümlelerin sayfalarda geçtiği doğrulandı. Tek fark altbilgi: "© 2026 · Bayram Can Erten" (sitenin ortak biçimi).
- **Dil:** yalnızca İngilizce. Oyun ve mağaza kayıtları İngilizce, kit metni "final English copy"; gizlilik politikasının kaynağı yalnızca İngilizce. Ana sayfa kartı Türkçe. (2026-12: oyun 1.0.4 ile 7 dilde; sayfalar yine İngilizce. Ayrıntılar tablosu, destek sorusu ve JSON-LD `inLanguage` oyunun dillerini gösterir.)
- **Görünüm:** Clutchly'nin bileşenleri ortak dosyaya alındı (`clutchly.css` → `app-page.css`, body sınıfı `app-page`); Clutchly'nin görünümü değişmedi. Oyunun paleti ve fontu `orbit-shift.css`'te. Hero'da oyundaki gibi iki yörünge, uyarılı (altın) ve yanan (kırmızı) yaylar, enerji noktaları ve dönen top (satır içi SVG, yalnızca hareket izni varsa döner).
- **Font:** Space Grotesk 500/700, oyundaki TTF'lerden Latin alt kümesi WOFF2 (~16 KB her biri), siteden sunuluyor (Google Fonts yok; üçüncü taraf istek yok, testle korunuyor). OFL lisans metni yanında.
- **Ekran görüntüleri:** kitteki görüntüler 660 px genişlikte; 400 px ve tam boy WebP. Oyun görüntülerinde durum çubuğu olmadığı için telefon çerçevesinde Dynamic Island çizilmiyor.
- **Mağaza rozetleri:** "Coming soon" (oyun 16 Kasım 2026'da mağazalara gönderilecek). `COMMON["app_store"|"google_play"]["live"]` ile açılır.
- **app-ads.txt:** kök adreste, `COMMON["admob_publisher_id"]` dolunca yayınlanır; AdMob hesabı henüz yok, bu yüzden şimdilik 404 (yer tutucu kimlikle yayınlamak yanlış olurdu).
- Lighthouse (yerel, üretim ayarları): masaüstü 3 sayfa 100/100/100/100; mobil performans 98–99 (yerel sunucuda sıkıştırma/önbellek yok), diğerleri 100. CLS 0.
- **app-ads.txt (2026-11-19):** AdMob hesabı açıldı; oyun deposundaki kit `pub-6390161146136411` ile güncellendi ("publish as is"). `/app-ads.txt` artık bu satırı `text/plain` olarak sunuyor.

## Tenis Asistanı Google Play — 2026-11-26

- Android sürümü (telefon + Wear OS) 2026-11-25'ten beri Play'de. Ana sayfa rozeti `https://play.google.com/store/apps/details?id=com.tennisassistant.app&hl=tr` (App Store'daki `?l=tr` ile aynı gerekçe: Türkçe sayfa, Türkçe mağaza).
- Kart metni "Apple Watch ve Wear OS saatle bilekten skor" oldu; teknoloji etiketlerine Wear OS eklendi.

## Orbit Shift App Store — 2026-12-05

- Oyun App Store'da yayında (Apple ID `6837284555`); Google Play üretim erişimi incelemede, rozeti "Yakında" kalıyor. Kullanıcı kararı: App Store, Play'den birkaç gün önce açılabilir.
- `/orbit-shift`: App Store rozeti `https://apps.apple.com/us/app/id6837284555` (sayfa İngilizce), Smart App Banner kendiliğinden açıldı. Ana sayfa kartı Türkçe link `https://apps.apple.com/tr/app/id6837284555?l=tr`.

## Orbit Shift Google Play — 2026-12-06

- Oyun Google Play'de yayında (`com.bayramcanerten.orbitshift`, 1.0.1, üretim tüm ülkeler). `COMMON["google_play"]["live"] = True`: `/orbit-shift` sayfasındaki Play rozeti linke döndü (sayfa İngilizce, dil parametresi yok).
- Ana sayfa kartı Türkçe link `https://play.google.com/store/apps/details?id=com.bayramcanerten.orbitshift&hl=tr` (Tenis Asistanı ile aynı gerekçe).

## Clutchly Google Play — 2026-12-06

- Android uygulaması (`com.bayramcanerten.clutchly`) Play'de yayında. Yapılanlar `Clutchly/docs/web/clutchly-site.md` → "Android additions" bölümünden; metinler birebir (bir betikle 59 cümle sayfada doğrulandı).
- **Rozet:** sitenin kendi rozet görünümü korundu (Google'ın resmî rozet görseli yerine; App Store rozetiyle aynı stil, üçüncü taraf görsel yok). Küçük yazı "Hemen indir" / "Get it on". Aynı işte eski bir hata düzeldi: App Store rozetinde "Download on the App Store" + "App Store" yazı iki kez çıkıyordu.
- **Gizlilik:** iki platform tek sayfada; bildirim jetonu, Firebase Cloud Messaging, RevenueCat ve abonelik süresi cümleleri belgedeki Android sürümüyle değişti. "Son güncelleme" 16 Ekim 2026 (Android uygulamasındaki politikanın tarihiyle ve belgedeki eklemelerin tarihiyle aynı).
- **Destek:** Android cevapları iPhone'daki karşılıklarının hemen altında "(Android)" ekiyle; giriş metni belgede değişmediği için aynı kaldı.
- **`/clutchly/delete`:** Play Console'da "Data deletion URL" olarak bu adres girilmişti ama sitede yoktu (404). Sayfa eklendi; altbilgide her Clutchly sayfasından link, site haritasında.
- **Galeri:** iPhone / Android sekmesi (WAI-ARIA tab deseni, ok tuşlarıyla gezilir). `<head>`'deki tek satırlık betik `html[data-screens]`'i ilk boyamadan önce kullanıcı aracısına göre ayarlar, CSS diğer seti gizler; böylece sayfa kaymaz (CLS 0). Android çerçevesinde Dynamic Island yerine kamera deliği. Android setinde `8-player-top` yok (belgedeki gibi).
- Ana sayfa kartının teknoloji etiketlerine Jetpack Compose eklendi.
- Lighthouse (yerel, üretim ayarları): ürün ve silme sayfası masaüstü 100/100/100/100; mobil performans 97–100 (yerel sunucuda sıkıştırma yok), diğerleri 100. CLS 0.

## Uygulamaların sosyal medya hesapları — 2026-12-12

| Konu | Karar | Not |
|---|---|---|
| Ana sayfa kartı | **A) Rozetlerden sonra ince ayraç + yuvarlak ikonlar** | Kullanıcı A/B/C örneklerinden seçti. Kart dar olduğunda (kapsayıcı sorgusu, 38rem altı) ikonlar kendi satırına ayraçsız geçer; ayraç satır başında asılı kalmaz |
| Ürün sayfası | **D) Sayfa sonunda "Bizi takip et / Follow us" bölümü** | Her hesap için yatay kart (ikon, platform, @kullanıcı adı); özellik kartlarının ikon stili, uygulamanın renkleriyle |
| Ürün sayfası altbilgisi | **E) Uygulamanın hesapları** | Clutchly ve Orbit Shift'in tüm sayfalarında kişisel GitHub/Instagram yerine; kişisel hesaplar ana sayfada kalır |
| Tek kaynak | `content.APP_SOCIALS` | Kullanıcı adından link kurulur; `None` olan platform gösterilmez. JSON-LD'ye `sameAs` olarak da girer |

- **Hesaplar** (2026-12-12'de profillerin açıklamasındaki site/uygulama linkiyle doğrulandı): Clutchly → Instagram `@clutchly.app`, TikTok `@clutchly.app`, YouTube `@clutchlyapp` · Orbit Shift → Instagram `@orbitshiftneon`, YouTube `@orbitshiftneon` · Tenis Asistanı → Instagram, TikTok, YouTube `@tenisasistani` (tenisasistani.com ile aynı).
- **Orbit Shift TikTok:** `@orbitshiftgame` (kullanıcı verdi, 2026-12-12; profil açıklaması Orbit Shift sayfasına bağlı). Diğer hesaplardan farklı ad.
- **X:** yalnız Clutchly'nin var: `@clutchlyapp` (kullanıcı istedi, 2026-12-12; profil açıklaması Clutchly sayfasına bağlı). Platform sırası Instagram, TikTok, YouTube, X. Clutchly kartı dört ikonla ~37,5rem istediği için ikonların kendi satırına geçtiği eşik 38rem'den 40rem'e çıktı. Takip kartları kendi genişliğine göre düzen seçer (kapsayıcı sorgusu, 16rem): dar kartta ikon üstte, genişte yan yana; dört kart yan yana sığınca hesap adları kelime ortasından bölünüyordu.
- **Metin:** "Bizi takip et" / "Follow us" başlıkları Clutchly ve Orbit Shift'in kaynak belgelerinde (clutchly-site.md, OrbitShift/docs/web) yok; site tarafında bilerek eklendi, belgelerle eşitlerken silinmemeli.
- **İkonlar:** TikTok dolu nota biçimi, YouTube sitenin çizgi ikonlarıyla aynı kalınlıkta yuvarlak dikdörtgen + oynat üçgeni.
- Lighthouse (yerel, üretim ayarları): ana sayfa mobil/masaüstü 100/100/100/100; Clutchly ve Orbit Shift masaüstü 100, mobil performans 97–99 (değişiklikten önce de yerelde 98; canlıda 100), diğerleri 100.

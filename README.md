# bayramcanerten.com

Kişisel kartvizit sitesi ve uygulamalarımın tanıtım/gizlilik/destek sayfaları (Clutchly, Orbit Shift). Django 5.2 LTS; Vercel'de (Hobby) Vercel Function olarak çalışır. Veritabanı, çerez ve kullanıcı girişi yoktur.

Canlı: https://bayramcanerten.com

| Adres | İçerik |
|---|---|
| `/` | Ana sayfa (Türkçe): projeler ve işletmeler |
| `/clutchly`, `/clutchly/privacy`, `/clutchly/support`, `/clutchly/delete` | Clutchly (TR/EN) |
| `/orbit-shift`, `/orbit-shift/privacy`, `/orbit-shift/support` | Orbit Shift: Neon Rush (EN) |
| `/app-ads.txt`, `/robots.txt`, `/sitemap.xml` | Mağaza/arama motoru dosyaları |

## Kurulum

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Yerelde çalıştırma

```bash
DEBUG=True python manage.py runserver
```

Tarayıcıda http://127.0.0.1:8000 adresini aç. `DEBUG` ayarlanmazsa site üretim modunda çalışır ve HTTPS'e yönlendirir.

## Test

```bash
python manage.py test
python manage.py check --deploy
```

Testler; ana sayfayı, 404'ü, SEO etiketlerini, `robots.txt`/`sitemap.xml`'i ve `content.py`'de adı geçen **her görselin gerçekten var olduğunu** kontrol eder. Bir görsel eklerken yolu yanlış yazarsan test bunu yakalar.

## İçerik düzenleme

Ana sayfanın **tüm** metinleri ve linkleri `core/content.py` dosyasındadır; uygulama sayfalarınınkiler `core/content_clutchly.py` ve `core/content_orbit_shift.py`'dedir. Şablonlarda sabit metin yoktur; çoğu değişiklik için yalnızca bu dosyaları düzenlemek yeterlidir.

### Yeni proje ekleme

`SITE["projects"]` listesine yeni bir sözlük ekle. Sıra, sitedeki sırayı belirler.

```python
{
    "name": "Proje Adı",
    "summary": "1–2 cümlelik açıklama.",
    # Logo yoksa: "logo": None,
    "logo": {"src": "core/img/proje-adi.webp", "width": 168, "height": 168},
    "badges": [
        {"kind": "web", "icon": "web", "label": "Web", "url": "https://..."},
        {"kind": "appstore", "icon": "appstore", "label": "App Store", "url": "https://apps.apple.com/..."},
        {"kind": "soon", "icon": "play", "label": "Google Play — Yakında", "url": None},
        {"kind": "live", "icon": "live", "label": "Canlıda", "url": None},
    ],
    # Ekran görüntüsü yoksa: "screenshots": [],
    "screenshots": [
        {
            "src": "core/img/proje-adi-1.webp",        # tam boy (tıklanınca açılır)
            "thumb": "core/img/proje-adi-1-800.webp",  # 800 px genişlik (kartta görünen)
            "width": 1600,   # tam boy görselin gerçek genişliği
            "height": 1000,  # tam boy görselin gerçek yüksekliği
            "alt": "Görselde ne olduğunu anlatan kısa cümle",
        },
    ],
},
```

**Alanlar**

| Alan | Açıklama |
|---|---|
| `name` | Kart başlığı |
| `summary` | Kısa açıklama |
| `logo` | Kare logo; kartta 56 px görünür. `None` ise logo alanı hiç çıkmaz |
| `badges` | Rozetler. `url` varsa tıklanabilir (mavi dolgulu), `None` ise düz etiket |
| `socials` | İsteğe bağlı: uygulamanın kendi hesapları; rozetlerden sonra ince bir ayraçla yuvarlak ikonlar olarak çıkar. Bkz. "Uygulamaların sosyal medya hesapları" |
| `screenshots` | İsteğe bağlı ekran görüntüleri; masaüstünde yan yana 2 sütun |

**Rozet türleri (`kind`)**: `web`, `appstore`, `googleplay` → linkli rozetler (aynı görünüm) · `soon` → kesik çizgili, soluk ("Yakında") · `live` → yeşil noktalı ("Canlıda").

**İkonlar (`icon`)**: `web`, `appstore`, `play`, `live`, `github`, `instagram`, `tiktok`, `youtube`, `x`, `map`, `store`. Yeni ikon gerekirse `core/templates/core/partials/icon.html` dosyasına eklenir.

### Yeni işletme ekleme

`SITE["businesses"]` listesine ekle:

```python
{
    "name": "İşletme Adı",
    "summary": "Kısa açıklama.",
    # Logo varsa "icon": None; yoksa "logo": None ve bir ikon (ör. "store")
    "logo": {"src": "core/img/isletme.webp", "width": 480, "height": 268},
    "icon": None,
    "links": [
        {"label": "Web", "icon": "web", "url": "https://..."},
        {"label": "Instagram", "icon": "instagram", "url": "https://instagram.com/..."},
        {"label": "Haritada gör", "icon": "map", "url": "https://maps.google.com/..."},
    ],
},
```

### Uygulamaların sosyal medya hesapları

Clutchly, Orbit Shift ve Tenis Asistanı'nın Instagram, TikTok, YouTube ve X hesapları `core/content.py`'deki `APP_SOCIALS` sözlüğündedir; yalnızca kullanıcı adı yazılır (başında `@` olmadan), linkler otomatik kurulur:

```python
"clutchly": _socials(instagram="clutchly.app", tiktok="clutchly.app", youtube="clutchlyapp", x="clutchlyapp"),
```

`None` bırakılan platform hiçbir yerde görünmez. Hesaplar şuralarda çıkar: ana sayfa kartı (rozetlerden sonra ikonlar), Clutchly ve Orbit Shift ürün sayfasının sonundaki "Bizi takip et / Follow us" bölümü, bu iki uygulamanın tüm sayfalarının altbilgisi (kişisel GitHub/Instagram yerine) ve ürün sayfalarının JSON-LD `sameAs` alanı.

### App Store linkleri

Ana sayfa Türkçe olduğu için App Store linklerinde ülke ve dil açıkça yazılır: `https://apps.apple.com/tr/app/id<uygulama-id>?l=tr`. Ülkesiz `/app/id…` linkini Apple bazen İngilizce mağazada açar; `/tr/` tek başına da web'de İngilizce gösterir, Türkçe için `?l=tr` gerekir.

### Google Play linkleri

Aynı mantıkla Türkçe için `&hl=tr` eklenir: `https://play.google.com/store/apps/details?id=<paket-adı>&hl=tr`. Bir uygulama Play'e çıkınca rozetini `soon` yerine şöyle yaz:

```python
{"kind": "googleplay", "icon": "play", "label": "Google Play", "url": "https://play.google.com/store/apps/details?id=...&hl=tr"},
```

Commit + push; site birkaç saniye içinde güncellenir.

## Görsel ekleme

- **Klasör:** `core/static/core/img/`
- **Biçim:** WebP (paylaşım görseli `og.jpg` hariç). Dosya adı küçük harf, Türkçe karakter ve boşluk yok: `proje-adi.webp`.
- **Boyutlar:**

| Görsel | Önerilen boyut |
|---|---|
| Proje logosu (kare) | 168 × 168 px |
| İşletme logosu | En fazla 480 px genişlik, **şeffaf arka plan** (koyu temada açık zeminde durur) |
| Ekran görüntüsü, tam boy | Olduğu gibi (≈1600–2000 px genişlik) |
| Ekran görüntüsü, küçük (`thumb`) | 800 px genişlik |

- **WebP'ye çevirme:** Kurulum gerektirmeyen en kolay yol https://squoosh.app — görseli sürükle, sağda **WebP** seç, gerekirse **Resize** ile genişliği ayarla, indir. Kalite 80 civarı yeterli.
- **Kişisel veri:** Ekran görüntülerinde müşteri/personel adı, telefon, TC no, tutar gibi bilgiler bulanıklaştırılmalı (KVKK). Tarayıcı adres çubuğu ve dahili panel adresleri kırpılmalı.
- `width`/`height` değerlerini görselin **gerçek** piksel boyutlarıyla yaz (Finder'da görsel → Bilgi Al). Sayfa yüklenirken kaymayı bu değerler önler.

## Yayın

`main` dalına her push'ta Vercel otomatik olarak **production**'a yayınlar (~20 sn). Diğer dallar önizleme (preview) adresi alır.

```bash
python manage.py test   # önce testler
git add -A
git commit -m "Add new project"
git push
```

- Vercel projesi: `bayramcanerten` (bayramcan17s-projects), bölge: Frankfurt (`vercel.json`).
- Domain: GoDaddy'de kayıtlı; DNS GoDaddy'de. Kayıtlar: `A @ 216.198.79.1`, `CNAME www 26626799dda9cd4c.vercel-dns-017.com`. SSL'i Vercel otomatik yeniler.

## Ortam değişkenleri

| Değişken | Açıklama |
|---|---|
| `SECRET_KEY` | Üretimde zorunlu. Vercel → Project → Settings → Environment Variables (Production ve Preview'da tanımlı) |
| `DEBUG` | `True` yalnızca yerelde. Varsayılan `False` |

## Clutchly sayfaları

`/clutchly`, `/clutchly/privacy`, `/clutchly/support` — App Store Connect ve Play Console'da gizlilik, destek ve pazarlama adresi olarak kullanılıyor; `/clutchly/delete` Play Console'daki "veri silme" adresi. **Adresleri değiştirme**.

- **Metinler:** `core/content_clutchly.py` (Türkçe ve İngilizce). Kaynak: `~/Desktop/Clutchly/docs/web/clutchly-site.md` (Android eklemeleri ve silme sayfası belgenin "Android additions" bölümünde). Gizlilik politikası iki platformda ortak ve uygulamadakiyle aynı olmalı; değişirse önce o belgeyi güncelle. Destek SSS'inde Android cevapları, iPhone'daki karşılığının hemen altında "(Android)" ekiyle durur.
- **Dil:** `?lang=tr` / `?lang=en`; parametre yoksa tarayıcının diline bakılır, o da yoksa İngilizce. Çerez kullanılmaz. Sayfalarda Google Fonts dahil hiçbir üçüncü taraf istek yoktur (sistem fontu).
- **App Store:** Kasım 2026'dan beri yayında (`COMMON["app_store"]["live"] = True`). Rozetler sayfanın diline göre bağlanır: Türkçe → `https://apps.apple.com/tr/app/id6821973888?l=tr` (Türkiye mağazası, Türkçe), İngilizce → `https://apps.apple.com/us/app/id6821973888`; Clutchly sayfalarında Safari'nin "Aç / Al" şeridi (`apple-itunes-app`) çıkıyor. `live` değeri `False` yapılırsa rozetler yeniden "Yakında" olur.
- **Google Play:** Aralık 2026'dan beri yayında (`COMMON["google_play"]`, paket `com.bayramcanerten.clutchly`). Rozet sayfanın diline göre `&hl=tr` / `&hl=en` ile bağlanır; JSON-LD'de `operatingSystem: "iOS, Android"` ve iki `installUrl`.
- **Logo:** `core/static/core/img/clutchly/icon-96|192|384.webp`, `favicon-32.png`, `apple-touch-icon.png` (1254 px kaynaktan üretildi). Logo değişirse bu dosyaları aynı adlarla yeniden üret; paylaşım görselleri (`og-tr.jpg`, `og-en.jpg`) da logoyu içerir.
- **Ekran görüntüleri:** iPhone `core/static/core/img/clutchly/<dil>/<ad>-400|800|full.webp` (App Store ham görüntüleri 1320×2868), Android `core/static/core/img/clutchly/android/<dil>/…` (Play ham görüntüleri 1080×2424, `Clutchly/docs/play/screens/raw/`). Yenilemek için ham görüntüleri aynı adlarla bu üç boyutta WebP'ye çevir. Galeride iPhone / Android sekmesi var: sayfanın başındaki tek satırlık betik ziyaretçinin cihazını ilk boyamadan önce seçer (Android'de Android sekmesi açılır, sayfa kaymaz); JS kapalıysa iki set başlıklarıyla alt alta görünür.

## Orbit Shift sayfaları

`/orbit-shift`, `/orbit-shift/privacy`, `/orbit-shift/support` — oyunun içindeki "Privacy policy" bağlantısı ve mağaza kayıtları bu adreslere gidiyor; **adresleri değiştirme**.

- **Metinler:** `core/content_orbit_shift.py` (yalnızca İngilizce; oyun da İngilizce). Kaynak: `~/Desktop/OrbitShift/docs/web/` (`game-page.md`, `privacy.md`, `support.md`). Gizlilik politikası oyundakiyle aynı olmalı; değişirse önce o belgeyi güncelle. Metinlerde küçük bir işaretleme var: `**kalın**`, `[yazı](adres)`, `{email}`.
- **Görünüm:** Clutchly ile ortak bileşenler `core/static/core/css/app-page.css`'te; oyunun renkleri (lacivert, camgöbeği, altın) ve fontu `orbit-shift.css`'te. Font Space Grotesk (SIL OFL, `core/static/core/fonts/`), sitenin kendisinden sunulur; üçüncü taraf istek yoktur.
- **Görseller:** `core/static/core/img/orbit-shift/` — `icon-96|192|384.webp`, `favicon-32.png`, `apple-touch-icon.png`, `og.jpg`, `screens/<ad>-400|full.webp` (ham görüntüler 660×1434). Oyunun görünümü değişirse `OrbitShift/docs/web/assets/` içinden aynı adlarla yeniden üret.
- **Mağazalar yayınlanınca:** `core/content_orbit_shift.py` → `COMMON`:
  - App Store: `"app_store": {"live": True, "id": "<uygulama-id>", "url": "https://apps.apple.com/us/app/id<uygulama-id>"}` (Safari'nin "Aç / Al" şeridi de kendiliğinden açılır).
  - Google Play: `"google_play"` içinde `"live": True` (adres hazır).
  - Ana sayfa kartındaki rozetleri de `core/content.py`'de güncelle (App Store için Türkçe link: `https://apps.apple.com/tr/app/id<uygulama-id>?l=tr`).
- **app-ads.txt:** `https://bayramcanerten.com/app-ads.txt` yayında; yayıncı kimliği `COMMON["admob_publisher_id"]` (`pub-6390161146136411`, kaynak `OrbitShift/docs/web/app-ads.txt`). Başka bir uygulama da AdMob kullanırsa aynı satır yeterli (kimlik hesap başına).

## Animasyonlar

Tüm efektler `core/static/core/css/site.css` (sonundaki "Motion" bölümü) ve `core/static/core/js/site.js` içindedir; harici kütüphane yoktur.

- Hareketler yalnızca ziyaretçi sisteminde "hareketi azalt" seçmemişse çalışır.
- JavaScript kapalıyken site eksiksiz çalışır; JS yalnızca tema düğmesi, imleç efektleri, ekran görüntüsü penceresi ve aktif menü bağlantısı içindir.
- Yeni bir kartın kaydırınca belirmesi için `reveal` sınıfı, imleç ışığı/eğimi için `data-spotlight data-tilt="3"` yeterli.
- Teknoloji etiketleri: proje sözlüğüne `"stack": ["Django", "..."]` ekle.

## Proje yapısı

```
config/                    Django ayarları, URL kökü, WSGI
core/
  content.py               Ana sayfanın TÜM metinleri ve linkleri
  content_clutchly.py      Clutchly sayfalarının metinleri (TR/EN)
  content_orbit_shift.py   Orbit Shift sayfalarının metinleri (EN)
  views.py                 Ana sayfa, 404, robots.txt, sitemap.xml
  clutchly.py              Clutchly sayfaları (dil seçimi dahil)
  orbit_shift.py           Orbit Shift sayfaları ve app-ads.txt
  jsonld.py                Arama motorları için JSON-LD yardımcısı
  urls.py                  Tüm adresler
  tests.py                 Testler
  templates/core/          base, index, 404; partials/, clutchly/, orbit_shift/
  static/core/             css/, js/, img/, fonts/, favicon/
docs/
  DECISIONS.md             Alınan kararlar ve gerekçeleri
  TODO.md                  Bekleyen ve isteğe bağlı işler
vercel.json                Vercel bölgesi (Frankfurt)
```

## Haklar

Bu depo, sitenin kaynağını şeffaf olması için açık tutar; bir açık kaynak lisansı yoktur. Metinler, logolar, ekran görüntüleri ve uygulama adları Bayram Can Erten'e aittir. Space Grotesk fontu SIL Open Font License ile dağıtılır (`core/static/core/fonts/space-grotesk-OFL.txt`).

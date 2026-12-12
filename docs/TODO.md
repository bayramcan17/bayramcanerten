# Yapılacaklar

_Eksik bilgi yok. Aşağıdakiler isteğe bağlı, ileride düşünülebilecek işler._

## Bekleyen

- [ ] **Orbit Shift TikTok hesabı** — kullanıcı adı bilinmiyor (`@orbitshiftneon` TikTok'ta yok). Öğrenilince `core/content.py` → `APP_SOCIALS["orbit_shift"]`'e `tiktok="..."` eklenir; ana sayfa kartı, ürün sayfası ve altbilgi kendiliğinden güncellenir.

## İsteğe bağlı

- [ ] **Kişisel e-posta** (`bayram@bayramcanerten.com`) — şimdilik atlandı. DNS GoDaddy'de; seçenekler: ücretsiz yönlendirme (ör. ImprovMX) veya ücretli posta kutusu. MX/TXT + SPF/DKIM/DMARC kayıtları GoDaddy'ye eklenir.
- [ ] **Ana sayfa fontunu (Fraunces) kendi sunucumuzda barındırma** — Google Fonts yerine; ziyaretçi IP'si Google'a gitmez. Uygulama sayfaları zaten üçüncü taraf istek yapmıyor.
- [ ] **Ziyaretçi istatistiği** — Vercel Web Analytics (çerezsiz, Hobby'de ücretsiz kota).
- [ ] Blog/notlar sayfası, ana sayfanın İngilizce sürümü, Tenis Asistanı tanıtım sayfası, /now sayfası.

## Tamamlananlar

- [x] Uygulamaların sosyal medya hesapları (2026-12-12): ana sayfa kartlarında ikonlar; Clutchly ve Orbit Shift'te "Bizi takip et" bölümü, altbilgide uygulama hesapları, JSON-LD `sameAs`.

- [x] Clutchly Google Play'de yayında (2026-12-06): ürün sayfası ve ana sayfa Play rozetleri linkli, gizlilik ve destekte Android eklemeleri, Play'in veri silme adresi `/clutchly/delete`, galeride iPhone / Android sekmesi.

- [x] Orbit Shift Google Play'de yayında (2026-12-06): ürün sayfası ve ana sayfa Play rozetleri linkli (`hl=tr` ana sayfada).

- [x] Orbit Shift App Store'da yayında (2026-12-05): ürün sayfası ve ana sayfa rozetleri linkli, Smart App Banner açık.

- [x] Tenis Asistanı Google Play'de yayında (2026-11-25): ana sayfa rozeti linkli (`com.tennisassistant.app`, Türkçe `hl=tr`); kartta Wear OS da anılıyor.

- [x] `app-ads.txt` yayında (2026-11-19): AdMob yayıncı kimliği `pub-6390161146136411`.

- [x] Clutchly App Store'da yayında (2026-11-14): rozetler gerçek linke döndü, Smart App Banner eklendi.

- [x] Clutchly logosu (2026-10-13): ürün sayfası, menü, Pro kartı, ana sayfa kartı, favicon ve paylaşım görselleri.

- [x] otel-panel ekran görüntüleri (2026-09-26): tarayıcı çubuğu ve panel adresi kırpıldı; tutarlar, firma adları ve açıklamalar (personel adları) bulanıklaştırıldı.
- [x] Erten Yapı Market logosu: yok, isim ve ikonla gösteriliyor.

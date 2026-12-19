"""Clutchly pages (/clutchly, /clutchly/privacy, /clutchly/support).

Text comes from Clutchly/docs/web/clutchly-site.md and must stay as written there:
the privacy policy has to match the in-app policy. Both languages share one structure.
"""

LANGUAGES = ("tr", "en")
DEFAULT_LANGUAGE = "en"

COMMON = {
    "name": "Clutchly",
    "email": "bayrammcan17@gmail.com",
    "controller": "Bayram Can Erten",
    # Live on the App Store since November 2026. Links name the storefront and the
    # page language explicitly (the bare /app/id… URL let Apple pick, often English):
    # Turkish pages open the Turkish store in Turkish, English pages the US store.
    "app_store": {
        "live": True,
        "id": "6821973888",
        "urls": {
            "tr": "https://apps.apple.com/tr/app/id6821973888?l=tr",
            "en": "https://apps.apple.com/us/app/id6821973888",
        },
    },
    # Live on Google Play since December 2026 (phone; package com.bayramcanerten.clutchly).
    # hl= opens the store page in the page's language.
    "google_play": {
        "live": True,
        "urls": {
            "tr": "https://play.google.com/store/apps/details?id=com.bayramcanerten.clutchly&hl=tr",
            "en": "https://play.google.com/store/apps/details?id=com.bayramcanerten.clutchly&hl=en",
        },
    },
    "stack": ["SwiftUI", "AlarmKit", "ActivityKit", "WidgetKit", "Jetpack Compose", "Supabase", "RevenueCat"],
    # Raw captures are 1320×2868; WebP copies live in core/static/core/img/clutchly/<lang>/.
    "screen_size": {"width": 1320, "height": 2868},
    "screens": [
        {"file": "1-tonight", "label": {"tr": "Bu Gece", "en": "Tonight"}},
        {"file": "2-game", "label": {"tr": "Maç sayfası", "en": "Game page"}},
        {"file": "4-morning", "label": {"tr": "Sabah özeti", "en": "Morning brief"}},
        {"file": "5-player", "label": {"tr": "Şut haritası", "en": "Shot chart"}},
        {"file": "7-player-milestones", "label": {"tr": "Dönüm noktaları", "en": "Milestones"}},
        {"file": "8-player-top", "label": {"tr": "Oyuncum", "en": "My Player"}},
        {"file": "3-rules", "label": {"tr": "Uyarı kuralları", "en": "Alert rules"}},
    ],
    "hero_screen": "1-tonight",
    # Android captures (1080×2424, Clutchly/docs/play/screens/raw/) in img/clutchly/android/<lang>/.
    # Same files and labels as the iPhone set, without "8-player-top".
    "android_screen_size": {"width": 1080, "height": 2424},
    "android_screens": [
        "1-tonight",
        "2-game",
        "4-morning",
        "5-player",
        "7-player-milestones",
        "3-rules",
    ],
}

TEXT = {
    "tr": {
        "locale": "tr_TR",
        "language_name": "Türkçe",
        "ui": {
            "nav_label": "Clutchly sayfaları",
            "home": "Bayram Can Erten — ana sayfa",
            "back": "Projeler",
            "theme_to_dark": "Koyu temaya geç",
            "theme_to_light": "Açık temaya geç",
            "language_label": "Dil",
            "zoom": "Büyüt",
            "close": "Kapat",
            "previous": "Önceki",
            "next": "Sonraki",
            "coming_soon": "Yakında",
            "app_store": "App Store",
            "google_play": "Google Play",
            "download_on": "Hemen indir",
            "get_it_on": "Hemen indir",
            "platforms_label": "Ekran görüntüleri için cihaz",
            "contents": "İçindekiler",
            "write_to_me": "E-posta gönder",
            "faq_title": "Sık sorulanlar",
            "privacy_link": "Gizlilik politikası",
            "screen_alt": "Clutchly ekran görüntüsü:",
        },
        "nav": {"product": "Clutchly", "privacy": "Gizlilik", "support": "Destek", "delete": "Veri silme"},
        "not_affiliated": "Clutchly, NBA ile bağlantılı değildir.",
        "product": {
            "title": "Clutchly: Basketbol Maç Takibi",
            "description": (
                "NBA'i uykundan olmadan takip et. Gece maçlarını Türkiye saatiyle gösterir, "
                "maç çekişmeli bitecekse seni uyandırır, sabah skoru söylemeden hangi maçın "
                "izlemeye değer olduğunu anlatır."
            ),
            "headline": "NBA'i uykundan olmadan takip et.",
            "subhead": (
                "Gece maçları, Türkiye saatiyle. Son dakikalar çekişirse seni uyandırırız; "
                "sabah skoru söylemeden hangi maçın izlemeye değer olduğunu anlatırız."
            ),
            "features_title": "Özellikler",
            "features": [
                {
                    "icon": "moon",
                    "title": "Uyanmaya değer mi?",
                    "text": (
                        "Her maça önceden puan veririz; gece 03:00'teki maç için alarm kurmaya "
                        "değer mi, tek bakışta görürsün."
                    ),
                },
                {
                    "icon": "bell",
                    "title": "Clutch uyarısı",
                    "text": (
                        "Maç son dakikalara çekişmeli girince haber veririz. Çekişmeli değilse "
                        "hiç rahatsız etmeyiz."
                    ),
                },
                {
                    "icon": "alarm",
                    "title": "Nöbet alarmı",
                    "text": (
                        "Clutch anı gece gelirse sessiz modu ve Odak'ı delen gerçek bir alarm "
                        "çalar; \"İzle\"ye bas, maç açılsın. iPhone'da iOS 26 ve sonrası gerekir."
                    ),
                },
                {
                    "icon": "shield",
                    "title": "Spoiler kalkanı",
                    "text": (
                        "Liste, bildirimler ve sabah özeti skoru ve kazananı göstermez; sen "
                        "istemedikçe."
                    ),
                },
                {
                    "icon": "sunrise",
                    "title": "Sabah özeti",
                    "text": "Dün gecenin maçları, kazananı söylemeden izlenebilirliğe göre sıralanır.",
                },
                {
                    "icon": "player",
                    "title": "Oyuncum",
                    "text": "Favori oyuncunun sezonu, şut haritası ve yaklaşan kariyer eşikleri.",
                },
            ],
            "screens_title": "Ekranlar",
            "plans_title": "Ücretsiz / Pro",
            "follow_title": "Bizi takip et",
            "plans": [
                {
                    "name": "Ücretsiz",
                    "items": [
                        "favori oyuncunun maçlarında clutch uyarısı",
                        "takvim ve maç öncesi puan",
                        "skorsuz sabah listesi",
                        "temel istatistikler",
                        "widget'lar",
                    ],
                    "note": None,
                },
                {
                    "name": "Clutchly Pro",
                    "items": [
                        "her maç için uyarı (takip ettiklerin, izlemeye değer maçlar, tüm maçlar, seçtiklerin)",
                        "Nöbet alarmı (iPhone'da iOS 26+)",
                        "kendi clutch tanımın",
                        "kilit ekranında canlı maç",
                        "sabah raporu (puan ve gerekçeler)",
                        "şut haritası ve dönüm noktaları",
                        "10 oyuncu takibi",
                    ],
                    "note": "Aylık veya yıllık; yıllıkta 1 hafta ücretsiz deneme.",
                },
            ],
        },
        "privacy": {
            "title": "Clutchly Gizlilik Politikası",
            "description": "Clutchly'nin hangi verileri sakladığı, neleri toplamadığı ve verilerinle ilgili hakların.",
            "updated": "Son güncelleme: 16 Ekim 2026",
            "sections": [
                {
                    "id": "kisaca",
                    "title": "Kısaca",
                    "paragraphs": [
                        "Clutchly'yi kullanmak için hesap açman, e-posta ya da adını vermen gerekmez. "
                        "Uygulama yalnızca sana maç uyarısı göndermek ve tercihlerini hatırlamak için "
                        "gereken verileri saklar. Konumunu almayız, reklam ya da takip yapmayız, verini satmayız."
                    ],
                },
                {
                    "id": "sakladiklarimiz",
                    "title": "Hangi verileri saklıyoruz",
                    "items": [
                        ("Anonim kullanıcı kimliği", "ilk açılışta otomatik oluşturulan rastgele bir kimlik. Seni tanımlayan bir bilgi içermez."),
                        ("Bildirim jetonları", "iPhone'da Apple'ın, Android'de Google'ın (Firebase Cloud Messaging) bu cihaza bildirim (iPhone'da Live Activity de) göndermek için verdiği jetonlar."),
                        ("Tercihlerin", "favori ve takip ettiğin oyuncular, uyarı, nöbet alarmı ve sabah özeti ayarların, spoiler kalkanı, uyarı açtığın ve skorunu gösterdiğin maçlar."),
                        ("Dil ve saat dilimi", "bildirim metinlerini ve alarm/sabah özeti saatlerini senin saatine göre ayarlamak için."),
                        ("Gönderim kayıtları", "aynı uyarıyı iki kez göndermemek için hangi maç uyarısının sana gittiği."),
                        ("Abonelik durumun", "Clutchly Pro'nun açık olup olmadığı, hangi plan olduğu ve ne zaman biteceği."),
                    ],
                },
                {
                    "id": "toplamadiklarimiz",
                    "title": "Neleri toplamıyoruz",
                    "paragraphs": [
                        "Konum, rehber, fotoğraf, reklam kimliği, kullanım analizi ya da çökme raporu "
                        "toplanmaz. Uygulamada üçüncü taraf analiz veya reklam aracı yoktur."
                    ],
                },
                {
                    "id": "paylasim",
                    "title": "Veriler nerede ve kimlerle",
                    "items": [
                        ("Supabase", "verilerin Avrupa Birliği'ndeki (Frankfurt) sunucularda saklanır."),
                        ("Apple Push Notification service", "bildirimler Apple üzerinden iletilir."),
                        ("Firebase Cloud Messaging (Google)", "Android'de bildirimler Google üzerinden iletilir."),
                        ("RevenueCat (ABD)", "Clutchly Pro satın alımları RevenueCat üzerinden doğrulanır. Anonim kullanıcı kimliğin ve satın alma geçmişin (ürün, tarih, fiyat) paylaşılır; ödeme bilgilerin Apple'da (Android'de Google Play'de) kalır, bize ya da RevenueCat'e gelmez."),
                        (None, "Maç ve oyuncu istatistikleri bir spor veri sağlayıcısından alınır; bu sağlayıcıya senin hakkında hiçbir veri gönderilmez."),
                    ],
                },
                {
                    "id": "sure",
                    "title": "Ne kadar süre",
                    "paragraphs": [
                        "Veriler hesabın durduğu sürece saklanır. Hesabını sildiğinde tamamı, RevenueCat'teki "
                        "kaydınla birlikte kalıcı olarak silinir. Aboneliğin Apple'da ya da Google Play'de sürer; "
                        "iptal etmek için App Store hesap ayarlarını ya da Google Play'deki Abonelikler sayfasını kullan."
                    ],
                },
                {
                    "id": "haklarin",
                    "title": "Hakların",
                    "paragraphs": [
                        "KVKK (6698 sayılı Kanun, md. 11) ve GDPR kapsamında verilerine erişme, düzeltme ve "
                        "silinmesini isteme hakkın var. Tüm verilerini uygulama içinden silebilirsin: "
                        "Ayarlar → Hesabımı ve verilerimi sil. Diğer talepler için: {email}"
                    ],
                },
                {
                    "id": "cocuklar",
                    "title": "Çocuklar",
                    "paragraphs": [
                        "Clutchly 13 yaşın altındaki çocuklara yönelik değildir ve bilerek onlardan veri toplamaz."
                    ],
                },
                {
                    "id": "degisiklikler",
                    "title": "Değişiklikler",
                    "paragraphs": [
                        "Bu politikayı güncellersek bu sayfadaki tarihi değiştiririz; önemli değişiklikleri "
                        "uygulamada da duyururuz."
                    ],
                },
                {
                    "id": "veri-sorumlusu",
                    "title": "Veri sorumlusu",
                    "paragraphs": ["Bayram Can Erten · {email}"],
                },
            ],
        },
        "support": {
            "title": "Clutchly Destek",
            "description": "Clutchly için iletişim ve sık sorulan sorular.",
            # "{email}" is rendered as a bold mailto link.
            "intro": (
                "Bir sorun mu var ya da önerin mi? Yaz: {email} (genellikle 1–2 gün içinde dönüyorum). "
                "Yazarken iPhone modelini, iOS sürümünü ve hangi maçta ne olduğunu eklersen hızlı çözerim."
            ),
            "faq": [
                (
                    "Uyarı neden gelmedi?",
                    "Uyarı yalnızca maç son dakikalara çekişmeli girince gelir (varsayılan: son 5 dakika, "
                    "fark 5 sayı veya daha az). Bildirim izni kapalıysa Clutchly Ayarlar'ın en üstünde uyarı "
                    "görürsün. Ücretsiz sürümde yalnızca favori oyuncunun maçları uyarı alır.",
                ),
                (
                    "Uyarı ne kadar hızlı gelir?",
                    "Canlı veri sahadan ortalama yarım dakika gecikmeyle gelir; uyarı \"son dakikalar "
                    "başlıyor\" der, anlık skor servisi değildir.",
                ),
                (
                    "Nöbet alarmı çalmadı.",
                    "Nöbet alarmı iPhone'da iOS 26 ve sonrasında çalışır; daha eski sürümlerde clutch anı "
                    "bildirimle gelir. "
                    "Alarm iznini (iPhone Ayarlar → Clutchly) ve Clutchly'deki alarm saat aralığını kontrol et. "
                    "Alarm her maçta bir kez ve yalnız clutch anı bu aralığa denk gelirse çalar. Uygulamayı "
                    "uygulama değiştiriciden kaydırıp kapatmak bildirimi engellemez.",
                ),
                (
                    "Nöbet alarmı çalmadı (Android).",
                    "Bildirim izni açık mı, Clutchly'deki alarm saat aralığı doğru mu bak. Telefon kilitliyken "
                    "alarm ekranı için Ayarlar → Uygulamalar → Clutchly → \"Tam ekran bildirimleri\" açık "
                    "olmalı. Bazı telefonlar (Xiaomi, Huawei, Samsung) pil tasarrufu için uygulamaları kapatır; "
                    "Clutchly'yi pil optimizasyonundan çıkar. Uygulamayı \"Durmaya zorla\" ile kapatırsan "
                    "bildirim gelmez.",
                ),
                (
                    "Skoru nasıl görürüm?",
                    "Spoiler kalkanı açıkken maç sayfasında \"Skoru göster\"e dokun; kalkanı Ayarlar'dan "
                    "tamamen kapatabilirsin.",
                ),
                (
                    "Aboneliğimi nasıl iptal ederim?",
                    "iPhone Ayarlar → adın → Abonelikler → Clutchly Pro. İptal edersen dönem sonuna kadar "
                    "Pro açık kalır.",
                ),
                (
                    "Aboneliğimi nasıl iptal ederim? (Android)",
                    "Google Play → profil → Ödemeler ve abonelikler → Abonelikler → Clutchly Pro.",
                ),
                (
                    "Yeni telefonda Pro'm görünmüyor.",
                    "Clutchly → Ayarlar → Clutchly Pro → \"Satın alımları geri yükle\".",
                ),
                (
                    "Yeni telefonda Pro'm görünmüyor (Android).",
                    "Aynı Google hesabıyla giriş yap, sonra Clutchly → Ayarlar → Clutchly Pro → \"Satın "
                    "alımları geri yükle\".",
                ),
                (
                    "Verilerimi nasıl silerim?",
                    "Clutchly → Ayarlar → Hesabımı ve verilerimi sil. Her şey sunucudan kalıcı olarak silinir.",
                ),
            ],
        },
        "delete": {
            "title": "Clutchly hesabını ve verilerini silme",
            "description": "Clutchly'deki anonim hesabını ve ona bağlı tüm verileri nasıl silersin.",
            "intro": (
                "Clutchly'de hesap açılmaz; ilk açılışta anonim bir kimlik oluşur. Bu kimliğe bağlı tüm "
                "verileri (tercihlerin, oyuncuların, bildirim jetonun, gönderim kayıtların, abonelik kaydın) "
                "silmenin iki yolu var:"
            ),
            "steps": [
                "Uygulamada: Ayarlar → Hesabımı ve verilerimi sil. Her şey sunucudan hemen ve kalıcı olarak silinir.",
                "Uygulama artık telefonunda değilse: {email} adresine \"Clutchly verilerimi silin\" yaz. Hesap "
                "olmadığı için seni ancak bir satın alma kaydıyla bulabiliriz: Clutchly Pro aldıysan App Store / "
                "Google Play makbuzundaki sipariş numarasını ekle. Talebin 30 gün içinde yerine getirilir. Hiç "
                "satın alma yapmadıysan sunucudaki anonim kayıtlar seni tanımlayan hiçbir bilgi içermez.",
            ],
            "outro": (
                "Aboneliğin silmeyle iptal olmaz; App Store veya Google Play'den iptal et. Saklanan başka veri yoktur."
            ),
            "email_subject": "Clutchly verilerimi silin",
        },
    },
    "en": {
        "locale": "en_US",
        "language_name": "English",
        "ui": {
            "nav_label": "Clutchly pages",
            "home": "Bayram Can Erten — home",
            "back": "Projects",
            "theme_to_dark": "Switch to dark theme",
            "theme_to_light": "Switch to light theme",
            "language_label": "Language",
            "zoom": "Enlarge",
            "close": "Close",
            "previous": "Previous",
            "next": "Next",
            "coming_soon": "Coming soon",
            "app_store": "App Store",
            "google_play": "Google Play",
            "download_on": "Download on the",
            "get_it_on": "Get it on",
            "platforms_label": "Device for screenshots",
            "contents": "Contents",
            "write_to_me": "Send an email",
            "faq_title": "FAQ",
            "privacy_link": "Privacy policy",
            "screen_alt": "Clutchly screenshot:",
        },
        "nav": {"product": "Clutchly", "privacy": "Privacy", "support": "Support", "delete": "Data deletion"},
        "not_affiliated": "Clutchly is not affiliated with the NBA.",
        "product": {
            # Matches the App Store name (2026-11-14); clutchly-site.md still says "Basketball Alerts".
            "title": "Clutchly: Basketball Alarm",
            "description": (
                "Follow the NBA without losing sleep. Clutchly shows late games in your time zone, "
                "wakes you up when a game is heading into a close finish, and tells you in the morning "
                "which games are worth watching — without the score."
            ),
            "headline": "Follow the NBA without losing sleep.",
            "subhead": (
                "Late games, in your time zone. If the finish gets close, we wake you up; in the morning "
                "we tell you what's worth watching, without the score."
            ),
            "features_title": "Features",
            "features": [
                {
                    "icon": "moon",
                    "title": "Worth waking up for?",
                    "text": (
                        "Every game gets a score in advance, so you know at a glance whether a 3 AM "
                        "tip-off deserves an alarm."
                    ),
                },
                {
                    "icon": "bell",
                    "title": "Clutch alerts",
                    "text": (
                        "We let you know when a game heads into a close finish. If it isn't close, "
                        "we won't bother you."
                    ),
                },
                {
                    "icon": "alarm",
                    "title": "Night Watch alarm",
                    "text": (
                        "If the clutch moment comes at night, a real alarm breaks through silent mode "
                        "and Focus. Tap \"Watch\" and the game opens. On iPhone, requires iOS 26 or later."
                    ),
                },
                {
                    "icon": "shield",
                    "title": "Spoiler shield",
                    "text": (
                        "The list, notifications and morning brief never show the score or the winner, "
                        "unless you ask."
                    ),
                },
                {
                    "icon": "sunrise",
                    "title": "Morning brief",
                    "text": "Last night's games ranked by watchability, without naming the winner.",
                },
                {
                    "icon": "player",
                    "title": "My Player",
                    "text": "Your favorite player's season, shot chart and upcoming career milestones.",
                },
            ],
            "screens_title": "Screens",
            "plans_title": "Free / Pro",
            "follow_title": "Follow us",
            "plans": [
                {
                    "name": "Free",
                    "items": [
                        "clutch alerts for your favorite player's games",
                        "schedule and pre-game scores",
                        "a spoiler-free morning list",
                        "basic stats",
                        "widgets",
                    ],
                    "note": None,
                },
                {
                    "name": "Clutchly Pro",
                    "items": [
                        "alerts for any game (players you follow, games worth watching, every game, or games you pick)",
                        "Night Watch alarm (iOS 26+ on iPhone)",
                        "your own clutch definition",
                        "live games on your Lock Screen",
                        "the morning report (scores and reasons)",
                        "shot charts and milestones",
                        "follow 10 players",
                    ],
                    "note": "Monthly or yearly; the yearly plan starts with a 1-week free trial.",
                },
            ],
        },
        "privacy": {
            "title": "Clutchly Privacy Policy",
            "description": "What Clutchly stores, what it doesn't collect, and your rights over your data.",
            "updated": "Last updated: October 16, 2026",
            "sections": [
                {
                    "id": "in-short",
                    "title": "In short",
                    "paragraphs": [
                        "You don't need an account, email or name to use Clutchly. The app only stores what it "
                        "needs to send you game alerts and remember your preferences. We don't collect your "
                        "location, show ads, track you, or sell your data."
                    ],
                },
                {
                    "id": "what-we-store",
                    "title": "What we store",
                    "items": [
                        ("Anonymous user ID", "a random ID created automatically on first launch. It contains nothing that identifies you."),
                        ("Push tokens", "on iPhone, tokens Apple issues to send notifications (and Live Activities) to this device; on Android, the token Google (Firebase Cloud Messaging) issues."),
                        ("Your preferences", "favorite and followed players, alert, Night Watch alarm and morning brief settings, the spoiler shield, and the games you turned alerts on for or revealed scores of."),
                        ("Language and time zone", "to write notifications in your language and time alarms and the morning brief to your clock."),
                        ("Delivery log", "which game alerts were sent to you, so the same alert never goes out twice."),
                        ("Your subscription status", "whether Clutchly Pro is on, which plan, and when it ends."),
                    ],
                },
                {
                    "id": "what-we-dont-collect",
                    "title": "What we don't collect",
                    "paragraphs": [
                        "No location, contacts, photos, advertising ID, usage analytics or crash reports are "
                        "collected. The app contains no third-party analytics or ad tools."
                    ],
                },
                {
                    "id": "where-your-data-goes",
                    "title": "Where your data goes",
                    "items": [
                        ("Supabase", "your data is stored on servers in the European Union (Frankfurt)."),
                        ("Apple Push Notification service", "notifications are delivered through Apple."),
                        ("Firebase Cloud Messaging (Google)", "on Android, notifications are delivered through Google."),
                        ("RevenueCat (USA)", "Clutchly Pro purchases are verified through RevenueCat. Your anonymous user ID and purchase history (product, date, price) are shared; your payment details stay with Apple (Google Play on Android) and never reach us or RevenueCat."),
                        (None, "Game and player stats come from a sports data provider; nothing about you is sent to that provider."),
                    ],
                },
                {
                    "id": "how-long",
                    "title": "How long",
                    "paragraphs": [
                        "Data is kept for as long as your account exists. When you delete your account, all of "
                        "it is deleted for good, including your RevenueCat record. Your subscription stays with "
                        "Apple or Google Play; cancel it in your App Store account settings or under "
                        "Subscriptions in Google Play."
                    ],
                },
                {
                    "id": "your-rights",
                    "title": "Your rights",
                    "paragraphs": [
                        "Under GDPR and Turkey's KVKK (Law No. 6698, Art. 11) you have the right to access, "
                        "correct and request deletion of your data. You can delete all your data in the app: "
                        "Settings → Delete my account and data. For other requests: {email}"
                    ],
                },
                {
                    "id": "children",
                    "title": "Children",
                    "paragraphs": [
                        "Clutchly is not directed at children under 13 and does not knowingly collect their data."
                    ],
                },
                {
                    "id": "changes",
                    "title": "Changes",
                    "paragraphs": [
                        "If we update this policy, we change the date on this page and announce significant "
                        "changes in the app."
                    ],
                },
                {
                    "id": "data-controller",
                    "title": "Data controller",
                    "paragraphs": ["Bayram Can Erten · {email}"],
                },
            ],
        },
        "support": {
            "title": "Clutchly Support",
            "description": "Contact and frequently asked questions for Clutchly.",
            "intro": (
                "Found a problem or have an idea? Write to {email} (I usually reply within 1–2 days). "
                "Including your iPhone model, iOS version and which game it was helps me fix things fast."
            ),
            "faq": [
                (
                    "Why didn't I get an alert?",
                    "Alerts only come when a game heads into a close finish (by default: last 5 minutes, margin "
                    "of 5 or less). If notifications are off, Clutchly shows a warning at the top of Settings. "
                    "On the free plan, only your favorite player's games send alerts.",
                ),
                (
                    "How fast are alerts?",
                    "Live data arrives about half a minute behind the court; an alert means \"the final minutes "
                    "are starting\", not a play-by-play feed.",
                ),
                (
                    "The Night Watch alarm didn't ring.",
                    "On iPhone, the Night Watch alarm needs iOS 26 or later; on earlier versions the clutch "
                    "moment arrives as a notification. "
                    "Check the alarm permission (iPhone Settings → Clutchly) and the alarm hours in Clutchly. It "
                    "rings once per game, and only if the clutch moment falls within those hours. Swiping the "
                    "app away doesn't block it.",
                ),
                (
                    "The Night Watch alarm didn't ring (Android).",
                    "Check that notifications are on and the alarm hours in Clutchly. For the alarm screen on a "
                    "locked phone, Settings → Apps → Clutchly → \"Full-screen notifications\" must be on. Some "
                    "phones (Xiaomi, Huawei, Samsung) stop apps to save battery; exclude Clutchly from battery "
                    "optimization. Force-stopping the app blocks notifications.",
                ),
                (
                    "How do I see the score?",
                    "With the spoiler shield on, tap \"Show score\" on the game page; you can turn the shield off "
                    "entirely in Settings.",
                ),
                (
                    "How do I cancel my subscription?",
                    "iPhone Settings → your name → Subscriptions → Clutchly Pro. After canceling, Pro stays on "
                    "until the end of the period.",
                ),
                (
                    "How do I cancel my subscription? (Android)",
                    "Google Play → profile → Payments & subscriptions → Subscriptions → Clutchly Pro.",
                ),
                (
                    "Pro doesn't show on my new phone.",
                    "Clutchly → Settings → Clutchly Pro → \"Restore purchases\".",
                ),
                (
                    "Pro doesn't show on my new phone (Android).",
                    "Sign in with the same Google account, then Clutchly → Settings → Clutchly Pro → \"Restore "
                    "purchases\".",
                ),
                (
                    "How do I delete my data?",
                    "Clutchly → Settings → Delete my account and data. Everything is permanently deleted from "
                    "the server.",
                ),
            ],
        },
        "delete": {
            "title": "Delete your Clutchly account and data",
            "description": "How to delete your anonymous Clutchly account and everything tied to it.",
            "intro": (
                "Clutchly has no sign-up; an anonymous ID is created on first launch. You can delete everything "
                "tied to it (your preferences, players, push token, delivery log and subscription record) in two "
                "ways:"
            ),
            "steps": [
                "In the app: Settings → Delete my account and data. Everything is removed from the server "
                "immediately and permanently.",
                "If the app is no longer on your phone: email {email} with \"Delete my Clutchly data\". With no "
                "account, we can only find you through a purchase: if you bought Clutchly Pro, include the order "
                "number from your App Store / Google Play receipt. We complete the request within 30 days. If you "
                "never bought anything, the anonymous records on the server contain nothing that identifies you.",
            ],
            "outro": "Deleting does not cancel a subscription; cancel it in the App Store or Google Play. No other data is kept.",
            "email_subject": "Delete my Clutchly data",
        },
    },
}

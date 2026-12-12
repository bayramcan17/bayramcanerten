"""Views for the Clutchly pages.

The URLs stay fixed (App Store and Google Play link to them). The language comes from
`?lang=tr|en`, otherwise from Accept-Language, otherwise English. No cookies are set.
"""

from django.http import Http404
from django.shortcuts import render
from django.utils.cache import patch_vary_headers

from . import content, content_clutchly
from .jsonld import json_ld

PAGES = {
    "product": "/clutchly",
    "privacy": "/clutchly/privacy",
    "support": "/clutchly/support",
    # Google Play's "data deletion" link.
    "delete": "/clutchly/delete",
}

EMAIL = object()  # Marker for "{email}" inside a text, rendered as a mailto link.


def negotiate_language(request):
    """Return (language, chosen_explicitly)."""
    requested = request.GET.get("lang", "").lower()
    if requested in content_clutchly.LANGUAGES:
        return requested, True

    ranked = []
    for index, part in enumerate(request.headers.get("Accept-Language", "").split(",")):
        code, _, params = part.strip().partition(";")
        quality = 1.0
        if params.strip().startswith("q="):
            try:
                quality = float(params.strip()[2:])
            except ValueError:
                quality = 0.0
        ranked.append((-quality, index, code.split("-")[0].strip().lower()))
    for negative_quality, _index, code in sorted(ranked):
        if negative_quality < 0 and code in content_clutchly.LANGUAGES:
            return code, False
    return content_clutchly.DEFAULT_LANGUAGE, False


def split_email(text):
    """Split a text on "{email}" so templates can render the address as a link."""
    parts = []
    for index, chunk in enumerate(text.split("{email}")):
        if index:
            parts.append(EMAIL)
        if chunk:
            parts.append(chunk)
    return parts


def _page_urls(lang):
    return {key: f"{path}?lang={lang}" for key, path in PAGES.items()}


def _context(request, page, lang, explicit):
    site_url = content.SITE["url"].rstrip("/")
    text = content_clutchly.TEXT[lang]
    other = "en" if lang == "tr" else "tr"
    path = PAGES[page]
    return {
        "site": content.SITE,
        "app": content_clutchly.COMMON,
        "app_socials": content.APP_SOCIALS["clutchly"],
        "t": text,
        "ui": text["ui"],
        "lang": lang,
        "page": page,
        "page_text": text[page],
        "urls": _page_urls(lang),
        "email_marker": EMAIL,
        # Each URL is its own canonical: the bare one is the x-default (negotiated) page.
        "canonical": f"{site_url}{path}?lang={lang}" if explicit else f"{site_url}{path}",
        "alternates": [
            {"hreflang": code, "url": f"{site_url}{path}?lang={code}"}
            for code in content_clutchly.LANGUAGES
        ]
        + [{"hreflang": "x-default", "url": f"{site_url}{path}"}],
        "languages": [
            {
                "code": code,
                "name": content_clutchly.TEXT[code]["language_name"],
                "url": f"{path}?lang={code}",
                "current": code == lang,
            }
            for code in content_clutchly.LANGUAGES
        ],
        "other_locale": content_clutchly.TEXT[other]["locale"],
        "og_image": f"{site_url}/static/core/img/clutchly/og-{lang}.jpg",
        "app_store_url": content_clutchly.COMMON["app_store"]["urls"][lang],
        "google_play_url": content_clutchly.COMMON["google_play"]["urls"][lang],
    }


def clutchly_page(request, page):
    if page not in PAGES:
        raise Http404
    lang, explicit = negotiate_language(request)
    context = _context(request, page, lang, explicit)

    if page == "privacy":
        # Explicit keys: a dict's own `.items` would shadow a missing "items" key in templates.
        context["sections"] = [
            {
                "id": section["id"],
                "title": section["title"],
                "paragraphs": [split_email(p) for p in section.get("paragraphs", [])],
                "entries": section.get("items", []),
            }
            for section in context["page_text"]["sections"]
        ]
    elif page == "support":
        context["intro"] = split_email(context["page_text"]["intro"])
    elif page == "delete":
        context["steps"] = [split_email(step) for step in context["page_text"]["steps"]]
    else:
        base = f"core/img/clutchly/{lang}/"
        context["screens"] = _screens(base, content_clutchly.COMMON["screens"], lang)
        context["screen_sets"] = _screen_sets(lang, context["screens"])
        hero = content_clutchly.COMMON["hero_screen"]
        context["hero"] = {
            "small": f"{base}{hero}-400.webp",
            "medium": f"{base}{hero}-800.webp",
        }
        context["json_ld"] = _software_json_ld(lang, context["canonical"])

    response = render(request, f"core/clutchly/{page}.html", context)
    # The same URL can answer in either language, so caches must key on the header.
    patch_vary_headers(response, ["Accept-Language"])
    return response


def _screens(base, screens, lang):
    return [
        {
            "label": screen["label"][lang],
            "small": f"{base}{screen['file']}-400.webp",
            "medium": f"{base}{screen['file']}-800.webp",
            "full": f"{base}{screen['file']}-full.webp",
        }
        for screen in screens
    ]


def _screen_sets(lang, iphone_screens):
    """The gallery's two tabs: iPhone first, Android (same labels, its own captures) second."""
    common = content_clutchly.COMMON
    labels = {screen["file"]: screen["label"] for screen in common["screens"]}
    android = [{"file": name, "label": labels[name]} for name in common["android_screens"]]
    return [
        {"id": "iphone", "name": "iPhone", "size": common["screen_size"], "screens": iphone_screens},
        {
            "id": "android",
            "name": "Android",
            "size": common["android_screen_size"],
            "screens": _screens(f"core/img/clutchly/android/{lang}/", android, lang),
        },
    ]


def _software_json_ld(lang, url):
    text = content_clutchly.TEXT[lang]["product"]
    data = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": content_clutchly.COMMON["name"],
        "operatingSystem": "iOS, Android",
        "applicationCategory": "SportsApplication",
        "description": text["description"],
        "inLanguage": ["tr", "en"],
        "url": url,
        "author": {"@type": "Person", "name": content.SITE["name"], "url": content.SITE["url"]},
    }
    installs = [
        store["urls"][lang]
        for store in (content_clutchly.COMMON["app_store"], content_clutchly.COMMON["google_play"])
        if store["live"]
    ]
    if installs:
        data["installUrl"] = installs[0] if len(installs) == 1 else installs
    if content.APP_SOCIALS["clutchly"]:
        data["sameAs"] = [social["url"] for social in content.APP_SOCIALS["clutchly"]]
    return json_ld(data)


def sitemap_entries():
    site_url = content.SITE["url"].rstrip("/")
    entries = []
    for path in PAGES.values():
        alternates = [
            {"hreflang": code, "url": f"{site_url}{path}?lang={code}"}
            for code in content_clutchly.LANGUAGES
        ] + [{"hreflang": "x-default", "url": f"{site_url}{path}"}]
        for alternate in alternates:
            entries.append({"loc": alternate["url"], "alternates": alternates})
    return entries

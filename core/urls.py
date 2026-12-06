from django.templatetags.static import static
from django.urls import path
from django.views.generic import RedirectView

from . import clutchly, orbit_shift, views

urlpatterns = [
    path("", views.index, name="index"),
    path("robots.txt", views.robots_txt, name="robots_txt"),
    path("sitemap.xml", views.sitemap_xml, name="sitemap_xml"),
    path(
        "favicon.ico",
        RedirectView.as_view(url=static("core/favicon/favicon.ico"), permanent=True),
    ),
    # Clutchly: the URLs without a trailing slash are the public ones (App Store / Google Play links).
    path("clutchly", clutchly.clutchly_page, {"page": "product"}, name="clutchly"),
    path("clutchly/privacy", clutchly.clutchly_page, {"page": "privacy"}, name="clutchly_privacy"),
    path("clutchly/support", clutchly.clutchly_page, {"page": "support"}, name="clutchly_support"),
    path("clutchly/delete", clutchly.clutchly_page, {"page": "delete"}, name="clutchly_delete"),
    path("clutchly/", RedirectView.as_view(url="/clutchly", query_string=True, permanent=True)),
    path("clutchly/privacy/", RedirectView.as_view(url="/clutchly/privacy", query_string=True, permanent=True)),
    path("clutchly/support/", RedirectView.as_view(url="/clutchly/support", query_string=True, permanent=True)),
    path("clutchly/delete/", RedirectView.as_view(url="/clutchly/delete", query_string=True, permanent=True)),
    # Orbit Shift: Neon Rush. The game and the store listings link to these exact URLs.
    path("orbit-shift", orbit_shift.orbit_shift_page, {"page": "product"}, name="orbit_shift"),
    path("orbit-shift/privacy", orbit_shift.orbit_shift_page, {"page": "privacy"}, name="orbit_shift_privacy"),
    path("orbit-shift/support", orbit_shift.orbit_shift_page, {"page": "support"}, name="orbit_shift_support"),
    path("orbit-shift/", RedirectView.as_view(url="/orbit-shift", query_string=True, permanent=True)),
    path("orbit-shift/privacy/", RedirectView.as_view(url="/orbit-shift/privacy", query_string=True, permanent=True)),
    path("orbit-shift/support/", RedirectView.as_view(url="/orbit-shift/support", query_string=True, permanent=True)),
    path("app-ads.txt", orbit_shift.app_ads_txt, name="app_ads_txt"),
]

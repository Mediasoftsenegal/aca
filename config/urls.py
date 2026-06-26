"""
URLconf principal — CLEAR FA Academy (sous-site formations de CLEAR Afrique francophone).
Destiné à être servi sur https://academy.clearfa.org
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from .sitemaps import BourseSitemap, FormateurSitemap, FormationSitemap, RessourceSitemap, StaticViewSitemap

sitemaps = {
    "formations": FormationSitemap,
    "formateurs": FormateurSitemap,
    "ressources": RessourceSitemap,
    "bourses": BourseSitemap,
    "pages": StaticViewSitemap,
}

urlpatterns = [
    path("admin/", admin.site.urls),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap"),

    path("", include("core.urls")),
    path("formations/", include("formations.urls")),
    path("formations-sur-mesure/", include("sur_mesure.urls")),
    path("formateurs/", include("formateurs.urls")),
    path("ressources/", include("ressources.urls")),
    path("bourses/", include("bourses.urls")),
    path("alumni/", include("alumni.urls")),
    path("certifications/", include("certifications.urls")),
    path("inscription/", include("inscriptions.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / "static")

admin.site.site_header = "CLEAR FA Academy — Administration"
admin.site.site_title = "CLEAR FA Academy"
admin.site.index_title = "Tableau de bord du sous-site Formations"

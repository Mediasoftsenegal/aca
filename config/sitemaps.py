from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from bourses.models import Bourse
from formateurs.models import Formateur
from formations.models import Formation
from ressources.models import Ressource


class FormationSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.9

    def items(self):
        return Formation.objects.filter(publie=True)

    def lastmod(self, obj):
        return obj.maj_le


class FormateurSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return Formateur.objects.filter(actif=True)


class RessourceSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return Ressource.objects.filter(publie=True)

    def lastmod(self, obj):
        return obj.maj_le


class BourseSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return Bourse.objects.filter(publie=True)

    def lastmod(self, obj):
        return obj.maj_le


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = "monthly"

    def items(self):
        return [
            "core:home", "formations:liste", "sur_mesure:page", "formateurs:liste",
            "ressources:liste", "bourses:liste", "alumni:liste", "certifications:liste",
            "inscriptions:formulaire", "core:contact",
        ]

    def location(self, item):
        return reverse(item)

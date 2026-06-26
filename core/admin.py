from django.contrib import admin

from .models import AtoutCLEAR, ChiffreCle, MessageContact, Partenaire, SiteConfiguration, Temoignage


@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Bannière d'accueil", {"fields": ("banniere_titre", "banniere_soustitre", "banniere_image", "slogan")}),
        ("Catalogue", {"fields": ("catalogue_pdf",)}),
        ("Coordonnées", {"fields": ("email_contact", "telephone_contact", "adresse", "site_parent_url")}),
        ("Réseaux sociaux", {"fields": ("facebook_url", "linkedin_url", "twitter_url", "youtube_url")}),
    )

    def has_add_permission(self, request):
        return not SiteConfiguration.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ChiffreCle)
class ChiffreCleAdmin(admin.ModelAdmin):
    list_display = ("valeur", "libelle", "ordre")
    list_editable = ("ordre",)
    ordering = ("ordre",)


@admin.register(AtoutCLEAR)
class AtoutCLEARAdmin(admin.ModelAdmin):
    list_display = ("titre", "actif", "ordre")
    list_editable = ("ordre", "actif")
    list_filter = ("actif",)


@admin.register(Partenaire)
class PartenaireAdmin(admin.ModelAdmin):
    list_display = ("nom", "actif", "ordre")
    list_editable = ("ordre", "actif")
    list_filter = ("actif",)
    search_fields = ("nom",)


@admin.register(Temoignage)
class TemoignageAdmin(admin.ModelAdmin):
    list_display = ("nom", "organisation", "contexte", "publie", "ordre")
    list_editable = ("ordre", "publie")
    list_filter = ("contexte", "publie")
    search_fields = ("nom", "organisation")


@admin.register(MessageContact)
class MessageContactAdmin(admin.ModelAdmin):
    list_display = ("nom", "email", "sujet", "cree_le", "traite")
    list_editable = ("traite",)
    list_filter = ("sujet", "traite", "cree_le")
    search_fields = ("nom", "email", "message")
    readonly_fields = ("nom", "email", "telephone", "sujet", "message", "cree_le")

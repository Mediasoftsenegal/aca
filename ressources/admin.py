from django.contrib import admin

from .models import CategorieRessource, Ressource


@admin.register(CategorieRessource)
class CategorieRessourceAdmin(admin.ModelAdmin):
    list_display = ("nom", "slug", "ordre")
    prepopulated_fields = {"slug": ("nom",)}


@admin.register(Ressource)
class RessourceAdmin(admin.ModelAdmin):
    list_display = ("titre", "categorie", "date_publication", "nb_telechargements", "publie")
    list_editable = ("publie",)
    list_filter = ("categorie", "publie")
    search_fields = ("titre", "description", "auteur_ou_source")
    prepopulated_fields = {"slug": ("titre",)}
    date_hierarchy = "date_publication"

from django.contrib import admin

from .models import Formateur, Publication


class PublicationInline(admin.TabularInline):
    model = Publication
    extra = 1


@admin.register(Formateur)
class FormateurAdmin(admin.ModelAdmin):
    list_display = ("nom_complet", "fonction_titre", "pays", "actif", "ordre")
    list_editable = ("ordre", "actif")
    list_filter = ("actif", "pays")
    search_fields = ("nom", "prenom", "fonction_titre", "expertises")
    prepopulated_fields = {"slug": ("prenom", "nom")}
    inlines = [PublicationInline]

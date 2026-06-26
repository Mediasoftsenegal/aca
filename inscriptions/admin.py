from django.contrib import admin

from .models import Inscription


@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ("prenom", "nom", "organisation", "formation", "pays", "statut", "cree_le")
    list_editable = ("statut",)
    list_filter = ("statut", "formation", "pays", "cree_le")
    search_fields = ("nom", "prenom", "organisation", "email")
    autocomplete_fields = ("formation",)
    date_hierarchy = "cree_le"

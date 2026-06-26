from django.contrib import admin

from .models import DemandeOffrePersonnalisee, DomaineIntervention, ReferenceClient


@admin.register(DomaineIntervention)
class DomaineInterventionAdmin(admin.ModelAdmin):
    list_display = ("titre", "ordre")
    list_editable = ("ordre",)


@admin.register(ReferenceClient)
class ReferenceClientAdmin(admin.ModelAdmin):
    list_display = ("nom_client", "annee", "ordre")
    list_editable = ("ordre",)


@admin.register(DemandeOffrePersonnalisee)
class DemandeOffrePersonnaliseeAdmin(admin.ModelAdmin):
    list_display = ("organisation", "contact_nom", "email", "domaine", "traite", "cree_le")
    list_editable = ("traite",)
    list_filter = ("domaine", "traite")
    search_fields = ("organisation", "contact_nom", "email")
    date_hierarchy = "cree_le"

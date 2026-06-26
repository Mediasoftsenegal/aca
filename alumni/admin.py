from django.contrib import admin

from .models import AlumniMembre, EvenementAlumni, OpportuniteAlumni


@admin.register(AlumniMembre)
class AlumniMembreAdmin(admin.ModelAdmin):
    list_display = ("nom_complet", "organisation_actuelle", "pays", "annee_formation", "publie", "ordre")
    list_editable = ("ordre", "publie")
    list_filter = ("publie", "pays")
    search_fields = ("nom_complet", "organisation_actuelle")


@admin.register(OpportuniteAlumni)
class OpportuniteAlumniAdmin(admin.ModelAdmin):
    list_display = ("titre", "type_opportunite", "date_limite", "publie")
    list_editable = ("publie",)
    list_filter = ("type_opportunite", "publie")
    search_fields = ("titre", "description")


@admin.register(EvenementAlumni)
class EvenementAlumniAdmin(admin.ModelAdmin):
    list_display = ("titre", "type_evenement", "date_debut", "publie")
    list_editable = ("publie",)
    list_filter = ("type_evenement", "publie")
    search_fields = ("titre", "description")

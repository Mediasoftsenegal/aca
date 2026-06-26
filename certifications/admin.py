from django.contrib import admin

from .models import Certification, ParcoursCertifiant


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("titre", "type_certification", "ordre")
    list_editable = ("ordre",)
    list_filter = ("type_certification",)


@admin.register(ParcoursCertifiant)
class ParcoursCertifiantAdmin(admin.ModelAdmin):
    list_display = ("titre", "credits_capitalisables", "duree_totale_texte", "publie", "ordre")
    list_editable = ("ordre", "publie")
    list_filter = ("publie",)
    filter_horizontal = ("formations",)

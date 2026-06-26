from django.contrib import admin

from .models import Bourse


@admin.register(Bourse)
class BourseAdmin(admin.ModelAdmin):
    list_display = ("titre", "statut", "date_ouverture", "date_limite", "publie")
    list_editable = ("statut", "publie")
    list_filter = ("statut", "publie")
    search_fields = ("titre", "description", "conditions")
    prepopulated_fields = {"slug": ("titre",)}
    date_hierarchy = "date_limite"

from django.contrib import admin

from .models import DocumentFormation, Formation, Pays, Theme


class DocumentFormationInline(admin.TabularInline):
    model = DocumentFormation
    extra = 1


@admin.register(Theme)
class ThemeAdmin(admin.ModelAdmin):
    list_display = ("nom", "slug")
    search_fields = ("nom",)
    prepopulated_fields = {"slug": ("nom",)}


@admin.register(Pays)
class PaysAdmin(admin.ModelAdmin):
    list_display = ("nom", "code_iso")
    search_fields = ("nom",)


@admin.register(Formation)
class FormationAdmin(admin.ModelAdmin):
    list_display = ("titre", "theme", "modalite", "lieu_affiche", "date_debut", "date_fin", "prix", "statut", "mise_en_avant", "publie")
    list_editable = ("statut", "mise_en_avant", "publie")
    list_filter = ("statut", "modalite", "theme", "pays", "publie", "mise_en_avant")
    search_fields = ("titre", "description")
    autocomplete_fields = ("theme", "pays", "formateurs")
    filter_horizontal = ("formateurs",)
    prepopulated_fields = {"slug": ("titre",)}
    date_hierarchy = "date_debut"
    inlines = [DocumentFormationInline]
    fieldsets = (
        ("Identification", {"fields": ("titre", "slug", "image", "theme", "statut", "publie", "mise_en_avant")}),
        ("Logistique", {"fields": ("modalite", "pays", "ville", "date_debut", "date_fin", "duree_jours", "places_disponibles")}),
        ("Tarification", {"fields": ("prix", "devise")}),
        ("Contenu pédagogique", {"fields": (
            "resume", "description", "objectifs_pedagogiques", "programme_detaille",
            "public_cible", "methodes_pedagogiques", "formateurs",
        )}),
    )

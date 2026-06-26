from django.db import models
from django.urls import reverse
from django.utils.text import slugify

from core.models import TimeStampedModel


class CategorieRessource(models.Model):
    """Catégories de ressources : guides, webinaires, études de cas, présentations, outils."""

    nom = models.CharField("Nom", max_length=120, unique=True)
    slug = models.SlugField("Slug", max_length=140, unique=True, blank=True)
    icone = models.CharField("Icône (classe ou emoji)", max_length=50, blank=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Catégorie de ressource"
        verbose_name_plural = "Catégories de ressources"
        ordering = ["ordre", "nom"]

    def __str__(self):
        return self.nom

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)


class Ressource(TimeStampedModel):
    """Une ressource pédagogique : guide, webinaire, étude de cas, présentation ou outil."""

    titre = models.CharField("Titre", max_length=250)
    slug = models.SlugField("Slug", max_length=270, unique=True, blank=True)
    categorie = models.ForeignKey(CategorieRessource, verbose_name="Catégorie", on_delete=models.PROTECT, related_name="ressources")
    image_couverture = models.ImageField("Image de couverture", upload_to="ressources/", blank=True, null=True)
    description = models.TextField("Description")
    fichier = models.FileField("Fichier (PDF, document...)", upload_to="ressources/fichiers/", blank=True, null=True)
    lien_externe = models.URLField(
        "Lien externe", blank=True, help_text="Pour un webinaire (vidéo Youtube) ou une ressource externe."
    )
    auteur_ou_source = models.CharField("Auteur / source", max_length=200, blank=True)
    date_publication = models.DateField("Date de publication")
    nb_telechargements = models.PositiveIntegerField("Nombre de téléchargements", default=0)
    publie = models.BooleanField("Publiée", default=True)

    class Meta:
        verbose_name = "Ressource"
        verbose_name_plural = "Ressources"
        ordering = ["-date_publication"]

    def __str__(self):
        return self.titre

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.titre)[:250]
            slug = base_slug
            i = 1
            while Ressource.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                i += 1
                slug = f"{base_slug}-{i}"
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("ressources:detail", kwargs={"slug": self.slug})

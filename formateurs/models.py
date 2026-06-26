from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Formateur(models.Model):
    """Fiche formateur : photo, biographie, expertise, publications, formations dispensées."""

    civilite = models.CharField(
        "Civilité", max_length=10, choices=[("M.", "M."), ("Mme", "Mme"), ("Dr", "Dr"), ("Pr", "Pr")], blank=True
    )
    prenom = models.CharField("Prénom", max_length=100)
    nom = models.CharField("Nom", max_length=100)
    slug = models.SlugField("Slug", max_length=220, unique=True, blank=True)
    photo = models.ImageField("Photo", upload_to="formateurs/", blank=True, null=True)
    fonction_titre = models.CharField("Fonction / titre", max_length=200, blank=True, help_text="Ex : Experte en suivi-évaluation")
    pays = models.CharField("Pays", max_length=100, blank=True)
    biographie = models.TextField("Biographie")
    expertises = models.CharField(
        "Domaines d'expertise", max_length=400, blank=True,
        help_text="Séparer les domaines par une virgule (ex : Évaluation d'impact, GRD, Genre)",
    )
    email = models.EmailField("E-mail", blank=True)
    linkedin_url = models.URLField("LinkedIn", blank=True)
    actif = models.BooleanField("Profil actif / visible", default=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Formateur·rice"
        verbose_name_plural = "Formateurs·rices"
        ordering = ["ordre", "nom"]

    def __str__(self):
        return self.nom_complet

    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}".strip()

    @property
    def liste_expertises(self):
        return [e.strip() for e in self.expertises.split(",") if e.strip()]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.nom_complet)[:200]
            slug = base_slug
            i = 1
            while Formateur.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                i += 1
                slug = f"{base_slug}-{i}"
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("formateurs:detail", kwargs={"slug": self.slug})


class Publication(models.Model):
    """Publication ou ressource associée à un formateur (article, étude, guide...)."""

    formateur = models.ForeignKey(Formateur, verbose_name="Formateur·rice", on_delete=models.CASCADE, related_name="publications")
    titre = models.CharField("Titre", max_length=250)
    annee = models.PositiveIntegerField("Année", blank=True, null=True)
    lien = models.URLField("Lien externe", blank=True)
    fichier = models.FileField("Fichier", upload_to="formateurs/publications/", blank=True, null=True)

    class Meta:
        verbose_name = "Publication"
        verbose_name_plural = "Publications"
        ordering = ["-annee"]

    def __str__(self):
        return self.titre

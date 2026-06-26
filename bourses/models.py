from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify

from core.models import TimeStampedModel


class Bourse(TimeStampedModel):
    """Bourse de formation : disponibilité, conditions, calendrier."""

    STATUT_CHOICES = [
        ("a_venir", "À venir"),
        ("ouverte", "Ouverte"),
        ("fermee", "Fermée"),
    ]

    titre = models.CharField("Titre de la bourse", max_length=200)
    slug = models.SlugField("Slug", max_length=220, unique=True, blank=True)
    image = models.ImageField("Image", upload_to="bourses/", blank=True, null=True)
    description = models.TextField("Présentation")
    conditions = models.TextField("Conditions d'éligibilité")
    couverture = models.CharField(
        "Couverture / montant", max_length=200, blank=True, help_text="Ex : Prise en charge à 100% (frais + hébergement)"
    )
    formation_associee = models.ForeignKey(
        "formations.Formation", verbose_name="Formation associée", on_delete=models.SET_NULL,
        null=True, blank=True, related_name="bourses",
    )
    date_ouverture = models.DateField("Date d'ouverture des candidatures")
    date_limite = models.DateField("Date limite de candidature")
    date_resultats = models.DateField("Date de publication des résultats", blank=True, null=True)
    formulaire = models.FileField("Formulaire de candidature", upload_to="bourses/formulaires/", blank=True, null=True)
    statut = models.CharField("Statut", max_length=20, choices=STATUT_CHOICES, default="a_venir")
    publie = models.BooleanField("Publiée", default=True)

    class Meta:
        verbose_name = "Bourse"
        verbose_name_plural = "Bourses"
        ordering = ["date_limite"]

    def __str__(self):
        return self.titre

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.titre)[:220]
            slug = base_slug
            i = 1
            while Bourse.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                i += 1
                slug = f"{base_slug}-{i}"
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("bourses:detail", kwargs={"slug": self.slug})

    @property
    def candidature_ouverte(self):
        today = timezone.localdate()
        return self.statut == "ouverte" and self.date_ouverture <= today <= self.date_limite

from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify

from core.models import TimeStampedModel


class Theme(models.Model):
    """Thème / catégorie d'une formation (ex : Suivi-évaluation, Données probantes, GRD...)."""

    nom = models.CharField("Nom du thème", max_length=120, unique=True)
    slug = models.SlugField("Slug", max_length=140, unique=True, blank=True)
    description = models.TextField("Description", blank=True)

    class Meta:
        verbose_name = "Thème"
        verbose_name_plural = "Thèmes"
        ordering = ["nom"]

    def __str__(self):
        return self.nom

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)


class Pays(models.Model):
    """Pays utilisé comme filtre et comme lieu de formation."""

    nom = models.CharField("Pays", max_length=100, unique=True)
    code_iso = models.CharField("Code ISO (2 lettres)", max_length=2, blank=True)

    class Meta:
        verbose_name = "Pays"
        verbose_name_plural = "Pays"
        ordering = ["nom"]

    def __str__(self):
        return self.nom


class Formation(TimeStampedModel):
    """Fiche formation : le cœur du sous-site (page Formations + page Fiche formation)."""

    MODALITE_CHOICES = [
        ("presentiel", "Présentiel"),
        ("en_ligne", "En ligne"),
        ("hybride", "Hybride"),
    ]
    STATUT_CHOICES = [
        ("brouillon", "Brouillon"),
        ("a_venir", "À venir"),
        ("inscriptions_ouvertes", "Inscriptions ouvertes"),
        ("complet", "Complet"),
        ("terminee", "Terminée"),
        ("archivee", "Archivée"),
    ]

    # En-tête
    titre = models.CharField("Titre", max_length=200)
    slug = models.SlugField("Slug", max_length=220, unique=True, blank=True)
    image = models.ImageField("Image de couverture", upload_to="formations/", blank=True, null=True)
    theme = models.ForeignKey(Theme, verbose_name="Thème", on_delete=models.SET_NULL, null=True, related_name="formations")
    modalite = models.CharField("Modalité", max_length=20, choices=MODALITE_CHOICES, default="presentiel")
    pays = models.ForeignKey(Pays, verbose_name="Pays", on_delete=models.SET_NULL, null=True, blank=True, related_name="formations")
    ville = models.CharField("Ville / lieu précis", max_length=150, blank=True)
    date_debut = models.DateField("Date de début")
    date_fin = models.DateField("Date de fin", blank=True, null=True)
    duree_jours = models.PositiveSmallIntegerField("Durée (en jours)", default=1)
    prix = models.DecimalField("Prix", max_digits=10, decimal_places=2, blank=True, null=True)
    devise = models.CharField("Devise", max_length=10, default="EUR")
    places_disponibles = models.PositiveIntegerField("Places disponibles", blank=True, null=True)

    # Contenu de la fiche
    resume = models.TextField("Résumé (affiché dans les listes/cartes)", max_length=300, blank=True)
    description = models.TextField("Présentation / description")
    objectifs_pedagogiques = models.TextField("Objectifs pédagogiques", blank=True)
    programme_detaille = models.TextField(
        "Programme détaillé", blank=True, help_text="Une ligne par module/jour."
    )
    public_cible = models.TextField("Public cible", blank=True)
    methodes_pedagogiques = models.TextField("Méthodes pédagogiques", blank=True)

    formateurs = models.ManyToManyField(
        "formateurs.Formateur", verbose_name="Formateurs", blank=True, related_name="formations"
    )

    statut = models.CharField("Statut", max_length=25, choices=STATUT_CHOICES, default="a_venir")
    mise_en_avant = models.BooleanField(
        "Mettre en avant sur la page d'accueil", default=False,
        help_text="Affichée dans le bloc « Formations à venir » de l'accueil.",
    )
    publie = models.BooleanField("Publiée", default=True)

    class Meta:
        verbose_name = "Formation"
        verbose_name_plural = "Formations"
        ordering = ["date_debut"]

    def __str__(self):
        return self.titre

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.titre)[:200]
            slug = base_slug
            i = 1
            while Formation.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                i += 1
                slug = f"{base_slug}-{i}"
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("formations:detail", kwargs={"slug": self.slug})

    @property
    def est_passee(self):
        reference = self.date_fin or self.date_debut
        return reference < timezone.localdate()

    @property
    def lieu_affiche(self):
        if self.modalite == "en_ligne":
            return "En ligne"
        parties = [p for p in [self.ville, self.pays.nom if self.pays else None] if p]
        return ", ".join(parties) if parties else "—"


class DocumentFormation(models.Model):
    """Documents téléchargeables associés à une fiche formation (programme PDF, fiche d'inscription...)."""

    formation = models.ForeignKey(Formation, verbose_name="Formation", on_delete=models.CASCADE, related_name="documents")
    titre = models.CharField("Titre du document", max_length=200)
    fichier = models.FileField("Fichier", upload_to="formations/documents/")
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Document de formation"
        verbose_name_plural = "Documents de formation"
        ordering = ["ordre", "id"]

    def __str__(self):
        return f"{self.titre} ({self.formation.titre})"

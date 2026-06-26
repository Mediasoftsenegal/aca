from django.core.validators import FileExtensionValidator
from django.db import models


class TimeStampedModel(models.Model):
    """Abstrait : ajoute les dates de création / mise à jour à tout modèle qui en hérite."""

    cree_le = models.DateTimeField("Créé le", auto_now_add=True)
    maj_le = models.DateTimeField("Mis à jour le", auto_now=True)

    class Meta:
        abstract = True


class SiteConfiguration(models.Model):
    """
    Réglages globaux du sous-site (singleton).
    Permet à l'équipe CLEAR FA de modifier la bannière d'accueil, le catalogue
    téléchargeable et les coordonnées de contact sans toucher au code.
    """

    banniere_titre = models.CharField("Titre de la bannière", max_length=200, default="CLEAR FA Academy")
    banniere_soustitre = models.TextField(
        "Sous-titre de la bannière",
        default=(
            "L'Académie du suivi-évaluation, des données probantes et de "
            "l'innovation publique en Afrique francophone"
        ),
    )
    banniere_image = models.ImageField("Image de fond de la bannière", upload_to="banniere/", blank=True, null=True)
    catalogue_pdf = models.FileField(
        "Catalogue des formations (PDF)",
        upload_to="catalogue/",
        blank=True,
        null=True,
        validators=[FileExtensionValidator(["pdf"])],
        help_text="Fichier proposé au téléchargement via le bouton « Télécharger le catalogue ».",
    )
    slogan = models.CharField(
        "Slogan",
        max_length=255,
        default="Les compétences pour des politiques publiques fondées sur les données probantes",
    )

    # Coordonnées (pied de page / page contact)
    email_contact = models.EmailField("E-mail de contact", default="clear@cesag.edu.sn")
    telephone_contact = models.CharField("Téléphone", max_length=50, default="(221) 33 839 74 74")
    adresse = models.CharField(
        "Adresse", max_length=255, default="CESAG — Boulevard Mamadou DIA, B.P. 3802, Dakar, Sénégal"
    )
    site_parent_url = models.URLField("URL du site institutionnel CLEAR FA", default="https://www.clearfa.org")
    facebook_url = models.URLField("Facebook", blank=True)
    linkedin_url = models.URLField("LinkedIn", blank=True)
    twitter_url = models.URLField("X / Twitter", blank=True)
    youtube_url = models.URLField("YouTube", blank=True)

    class Meta:
        verbose_name = "Configuration du site"
        verbose_name_plural = "Configuration du site"

    def __str__(self):
        return "Configuration du site CLEAR FA Academy"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def delete(self, *args, **kwargs):
        pass  # le singleton ne doit jamais être supprimé


class ChiffreCle(models.Model):
    """Bloc « chiffres clés » de la page d'accueil (ex: +3000 personnes formées)."""

    valeur = models.CharField("Valeur", max_length=20, help_text="Ex : +3000, +100, +40 ans")
    libelle = models.CharField("Libellé", max_length=120, help_text="Ex : personnes formées")
    icone = models.CharField(
        "Icône (classe ou emoji)", max_length=50, blank=True, help_text="Ex : 🎓, 👩‍🏫, 📅"
    )
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Chiffre clé"
        verbose_name_plural = "Chiffres clés"
        ordering = ["ordre", "id"]

    def __str__(self):
        return f"{self.valeur} {self.libelle}"


class AtoutCLEAR(models.Model):
    """Bloc « Pourquoi choisir CLEAR FA ? »."""

    titre = models.CharField("Titre", max_length=120)
    description = models.TextField("Description", blank=True)
    icone = models.CharField("Icône (classe ou emoji)", max_length=50, blank=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)
    actif = models.BooleanField("Actif", default=True)

    class Meta:
        verbose_name = "Atout CLEAR FA"
        verbose_name_plural = "Pourquoi choisir CLEAR FA ?"
        ordering = ["ordre", "id"]

    def __str__(self):
        return self.titre


class Partenaire(models.Model):
    """Logos partenaires affichés en page d'accueil (CESAG, GEI, Banque mondiale, UNICEF, AFD, 3ie...)."""

    nom = models.CharField("Nom du partenaire", max_length=150)
    logo = models.ImageField("Logo", upload_to="partenaires/")
    site_web = models.URLField("Site web", blank=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)
    actif = models.BooleanField("Actif", default=True)

    class Meta:
        verbose_name = "Partenaire"
        verbose_name_plural = "Partenaires"
        ordering = ["ordre", "nom"]

    def __str__(self):
        return self.nom


class Temoignage(models.Model):
    """
    Témoignages utilisés dans le carrousel de la page d'accueil et dans la page Alumni.
    Le champ `contexte` permet de choisir où le témoignage doit apparaître.
    """

    CONTEXTE_CHOICES = [
        ("accueil", "Page d'accueil"),
        ("alumni", "Page Alumni"),
        ("les_deux", "Accueil et Alumni"),
    ]

    nom = models.CharField("Nom complet", max_length=150)
    fonction = models.CharField("Fonction", max_length=150, blank=True)
    organisation = models.CharField("Organisation", max_length=150, blank=True)
    pays = models.CharField("Pays", max_length=100, blank=True)
    photo = models.ImageField("Photo", upload_to="temoignages/", blank=True, null=True)
    contenu = models.TextField("Témoignage")
    contexte = models.CharField("Afficher sur", max_length=20, choices=CONTEXTE_CHOICES, default="accueil")
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)
    publie = models.BooleanField("Publié", default=True)

    class Meta:
        verbose_name = "Témoignage"
        verbose_name_plural = "Témoignages"
        ordering = ["ordre", "-id"]

    def __str__(self):
        return f"{self.nom} — {self.organisation or self.fonction}"


class MessageContact(TimeStampedModel):
    """Messages envoyés depuis le formulaire de la page Contact."""

    SUJET_CHOICES = [
        ("information", "Demande d'information"),
        ("inscription", "Question sur une inscription"),
        ("partenariat", "Proposition de partenariat"),
        ("formateur", "Devenir formateur·rice"),
        ("autre", "Autre"),
    ]

    nom = models.CharField("Nom complet", max_length=150)
    email = models.EmailField("E-mail")
    telephone = models.CharField("Téléphone", max_length=50, blank=True)
    sujet = models.CharField("Sujet", max_length=20, choices=SUJET_CHOICES, default="information")
    message = models.TextField("Message")
    traite = models.BooleanField("Traité", default=False)

    class Meta:
        verbose_name = "Message de contact"
        verbose_name_plural = "Messages de contact"
        ordering = ["-cree_le"]

    def __str__(self):
        return f"{self.nom} — {self.get_sujet_display()} ({self.cree_le:%d/%m/%Y})"

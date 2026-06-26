from django.db import models

from core.models import TimeStampedModel


class AlumniMembre(models.Model):
    """Annuaire de la communauté de pratique des anciens participants."""

    nom_complet = models.CharField("Nom complet", max_length=150)
    photo = models.ImageField("Photo", upload_to="alumni/", blank=True, null=True)
    pays = models.CharField("Pays", max_length=100, blank=True)
    organisation_actuelle = models.CharField("Organisation actuelle", max_length=200, blank=True)
    fonction_actuelle = models.CharField("Fonction actuelle", max_length=200, blank=True)
    annee_formation = models.PositiveIntegerField("Année de formation", blank=True, null=True)
    formation_suivie = models.ForeignKey(
        "formations.Formation", verbose_name="Formation suivie", on_delete=models.SET_NULL,
        null=True, blank=True, related_name="anciens_participants",
    )
    linkedin_url = models.URLField("LinkedIn", blank=True)
    publie = models.BooleanField("Visible dans l'annuaire", default=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Membre Alumni"
        verbose_name_plural = "Annuaire Alumni"
        ordering = ["ordre", "nom_complet"]

    def __str__(self):
        return self.nom_complet


class OpportuniteAlumni(TimeStampedModel):
    """Opportunités partagées avec la communauté alumni (emploi, appel à candidatures...)."""

    TYPE_CHOICES = [
        ("emploi", "Offre d'emploi"),
        ("stage", "Stage"),
        ("appel_a_candidatures", "Appel à candidatures"),
        ("bourse", "Bourse"),
        ("autre", "Autre"),
    ]

    titre = models.CharField("Titre", max_length=250)
    type_opportunite = models.CharField("Type", max_length=25, choices=TYPE_CHOICES, default="emploi")
    description = models.TextField("Description")
    lien = models.URLField("Lien / postuler", blank=True)
    date_limite = models.DateField("Date limite", blank=True, null=True)
    publie = models.BooleanField("Publiée", default=True)

    class Meta:
        verbose_name = "Opportunité Alumni"
        verbose_name_plural = "Opportunités Alumni"
        ordering = ["-cree_le"]

    def __str__(self):
        return self.titre


class EvenementAlumni(TimeStampedModel):
    """Événements de la communauté (rencontres, webinaires, conférences alumni)."""

    TYPE_CHOICES = [
        ("rencontre", "Rencontre"),
        ("webinaire", "Webinaire"),
        ("conference", "Conférence"),
        ("autre", "Autre"),
    ]

    titre = models.CharField("Titre", max_length=250)
    type_evenement = models.CharField("Type", max_length=20, choices=TYPE_CHOICES, default="rencontre")
    description = models.TextField("Description")
    date_debut = models.DateTimeField("Date et heure")
    lieu_ou_lien = models.CharField("Lieu ou lien de connexion", max_length=250, blank=True)
    image = models.ImageField("Image", upload_to="alumni/evenements/", blank=True, null=True)
    publie = models.BooleanField("Publié", default=True)

    class Meta:
        verbose_name = "Événement Alumni"
        verbose_name_plural = "Événements Alumni"
        ordering = ["-date_debut"]

    def __str__(self):
        return self.titre

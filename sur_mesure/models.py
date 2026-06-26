from django.db import models

from core.models import TimeStampedModel


class DomaineIntervention(models.Model):
    """Domaines d'intervention proposés en formation sur mesure."""

    titre = models.CharField("Titre", max_length=150)
    description = models.TextField("Description", blank=True)
    icone = models.CharField("Icône (classe ou emoji)", max_length=50, blank=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Domaine d'intervention"
        verbose_name_plural = "Domaines d'intervention"
        ordering = ["ordre", "titre"]

    def __str__(self):
        return self.titre


class ReferenceClient(models.Model):
    """Références / organisations ayant bénéficié d'une formation sur mesure."""

    nom_client = models.CharField("Nom de l'organisation", max_length=200)
    logo = models.ImageField("Logo", upload_to="sur_mesure/references/", blank=True, null=True)
    description = models.TextField("Description de l'intervention", blank=True)
    annee = models.PositiveIntegerField("Année", blank=True, null=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Référence"
        verbose_name_plural = "Références"
        ordering = ["ordre", "-annee"]

    def __str__(self):
        return self.nom_client


class DemandeOffrePersonnalisee(TimeStampedModel):
    """Formulaire « Demander une offre personnalisée » de la page Formations sur mesure."""

    organisation = models.CharField("Organisation", max_length=200)
    contact_nom = models.CharField("Nom du contact", max_length=150)
    fonction = models.CharField("Fonction", max_length=150, blank=True)
    email = models.EmailField("E-mail")
    telephone = models.CharField("Téléphone", max_length=50, blank=True)
    pays = models.CharField("Pays", max_length=100, blank=True)
    domaine = models.ForeignKey(
        DomaineIntervention, verbose_name="Domaine concerné", on_delete=models.SET_NULL, null=True, blank=True
    )
    besoin_description = models.TextField("Description du besoin")
    nombre_participants = models.PositiveIntegerField("Nombre de participants estimé", blank=True, null=True)
    delai_souhaite = models.CharField("Délai souhaité", max_length=150, blank=True)
    traite = models.BooleanField("Traitée", default=False)

    class Meta:
        verbose_name = "Demande d'offre personnalisée"
        verbose_name_plural = "Demandes d'offre personnalisée"
        ordering = ["-cree_le"]

    def __str__(self):
        return f"{self.organisation} — {self.contact_nom}"

from django.db import models

from core.models import TimeStampedModel


class Inscription(TimeStampedModel):
    """
    Formulaire d'inscription centralisé (page Inscription).
    Champs strictement conformes au cahier des charges :
    nom, prénom, organisation, fonction, pays, téléphone, email, formation choisie.
    """

    STATUT_CHOICES = [
        ("en_attente", "En attente de traitement"),
        ("confirmee", "Confirmée"),
        ("liste_attente", "Liste d'attente"),
        ("annulee", "Annulée"),
    ]

    nom = models.CharField("Nom", max_length=100)
    prenom = models.CharField("Prénom", max_length=100)
    organisation = models.CharField("Organisation", max_length=200)
    fonction = models.CharField("Fonction", max_length=150)
    pays = models.CharField("Pays", max_length=100)
    telephone = models.CharField("Téléphone", max_length=50)
    email = models.EmailField("E-mail")
    formation = models.ForeignKey(
        "formations.Formation", verbose_name="Formation choisie", on_delete=models.PROTECT, related_name="inscriptions"
    )
    message = models.TextField("Message complémentaire (facultatif)", blank=True)
    statut = models.CharField("Statut", max_length=20, choices=STATUT_CHOICES, default="en_attente")

    class Meta:
        verbose_name = "Inscription"
        verbose_name_plural = "Inscriptions"
        ordering = ["-cree_le"]

    def __str__(self):
        return f"{self.prenom} {self.nom} — {self.formation}"

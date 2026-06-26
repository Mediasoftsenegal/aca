from django.db import models


class Certification(models.Model):
    """Attestations et certificats délivrés par CLEAR FA Academy."""

    TYPE_CHOICES = [
        ("attestation", "Attestation de participation"),
        ("certificat", "Certificat de réussite"),
    ]

    titre = models.CharField("Titre", max_length=200)
    type_certification = models.CharField("Type", max_length=20, choices=TYPE_CHOICES, default="attestation")
    description = models.TextField("Description")
    criteres_obtention = models.TextField("Critères d'obtention", blank=True)
    image_modele = models.ImageField("Visuel / modèle", upload_to="certifications/", blank=True, null=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Certification"
        verbose_name_plural = "Attestations et certificats"
        ordering = ["ordre", "titre"]

    def __str__(self):
        return self.titre


class ParcoursCertifiant(models.Model):
    """Parcours certifiant regroupant plusieurs formations et capitalisant des crédits."""

    titre = models.CharField("Titre du parcours", max_length=200)
    description = models.TextField("Description")
    formations = models.ManyToManyField(
        "formations.Formation", verbose_name="Formations composant le parcours", related_name="parcours_certifiants", blank=True
    )
    credits_capitalisables = models.PositiveIntegerField("Crédits capitalisables", default=0)
    duree_totale_texte = models.CharField("Durée totale", max_length=100, blank=True, help_text="Ex : 12 jours sur 6 mois")
    publie = models.BooleanField("Publié", default=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Parcours certifiant"
        verbose_name_plural = "Parcours certifiants"
        ordering = ["ordre", "titre"]

    def __str__(self):
        return self.titre

from django import forms

from core.forms import CaptchaForm

from .models import DemandeOffrePersonnalisee


class DemandeOffrePersonnaliseeForm(CaptchaForm, forms.ModelForm):
    class Meta:
        model = DemandeOffrePersonnalisee
        fields = [
            "organisation", "contact_nom", "fonction", "email", "telephone", "pays",
            "domaine", "besoin_description", "nombre_participants", "delai_souhaite",
        ]
        widgets = {
            "besoin_description": forms.Textarea(attrs={"rows": 5, "placeholder": "Décrivez votre besoin de formation sur mesure"}),
        }

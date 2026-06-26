from django import forms

from core.forms import CaptchaForm
from formations.models import Formation

from .models import Inscription


class InscriptionForm(CaptchaForm, forms.ModelForm):
    formation = forms.ModelChoiceField(
        queryset=Formation.objects.filter(publie=True).order_by("date_debut"),
        label="Formation choisie",
        empty_label="Sélectionnez une formation",
    )

    class Meta:
        model = Inscription
        fields = ["nom", "prenom", "organisation", "fonction", "pays", "telephone", "email", "formation", "message"]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 4, "placeholder": "Précisions utiles (facultatif)"}),
        }

    def __init__(self, *args, **kwargs):
        formation_initiale = kwargs.pop("formation_initiale", None)
        super().__init__(*args, **kwargs)
        if formation_initiale:
            self.fields["formation"].initial = formation_initiale

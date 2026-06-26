from django import forms

from .models import MessageContact


class CaptchaForm(forms.Form):
    """
    Mixin de formulaire ajoutant un champ de vérification humaine (captcha
    visuel auto-hébergé). Le code attendu est comparé à celui stocké en
    session par la vue `core.views.captcha_image`.

    Usage : class MonFormulaire(CaptchaForm, forms.ModelForm): ...
    Et transmettre `request=self.request` lors de l'instanciation du formulaire
    (voir `get_form_kwargs` dans les vues correspondantes).
    """

    captcha = forms.CharField(
        label="Code de vérification",
        max_length=8,
        widget=forms.TextInput(attrs={
            "placeholder": "Saisissez le code affiché",
            "autocomplete": "off",
        }),
        help_text="Saisissez les caractères affichés dans l'image (insensible à la casse).",
    )

    def __init__(self, *args, request=None, **kwargs):
        self.request = request
        super().__init__(*args, **kwargs)

    def clean_captcha(self):
        valeur_saisie = (self.cleaned_data.get("captcha") or "").strip().upper()
        code_attendu = self.request.session.get("captcha_code") if self.request else None

        # Usage unique : le code est invalidé dès qu'il a été soumis,
        # qu'il soit correct ou non, pour empêcher toute réutilisation.
        if self.request:
            self.request.session.pop("captcha_code", None)

        if not code_attendu or valeur_saisie != code_attendu:
            raise forms.ValidationError(
                "Le code de vérification est incorrect ou a expiré. Veuillez réessayer."
            )
        return valeur_saisie


class ContactForm(CaptchaForm, forms.ModelForm):
    class Meta:
        model = MessageContact
        fields = ["nom", "email", "telephone", "sujet", "message"]
        widgets = {
            "nom": forms.TextInput(attrs={"placeholder": "Votre nom complet"}),
            "email": forms.EmailInput(attrs={"placeholder": "vous@exemple.com"}),
            "telephone": forms.TextInput(attrs={"placeholder": "+221 ..."}),
            "message": forms.Textarea(attrs={"rows": 5, "placeholder": "Votre message"}),
        }

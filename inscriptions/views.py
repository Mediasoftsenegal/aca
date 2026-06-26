from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView

from formations.models import Formation

from .forms import InscriptionForm
from .models import Inscription


class InscriptionCreateView(CreateView):
    """
    Page Inscription — formulaire centralisé.
    Si l'URL contient ?formation=<slug>, le champ formation est pré-rempli
    (utilisé par le bouton « S'inscrire » des fiches formation).
    """

    model = Inscription
    form_class = InscriptionForm
    template_name = "inscriptions/formulaire.html"
    success_url = reverse_lazy("inscriptions:merci")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["request"] = self.request
        slug = self.request.GET.get("formation")
        if slug:
            formation = Formation.objects.filter(slug=slug, publie=True).first()
            if formation:
                kwargs["formation_initiale"] = formation
        return kwargs

    def form_valid(self, form):
        messages.success(self.request, "Votre demande d'inscription a bien été enregistrée.")
        return super().form_valid(form)


class InscriptionMerciView(TemplateView):
    template_name = "inscriptions/merci.html"

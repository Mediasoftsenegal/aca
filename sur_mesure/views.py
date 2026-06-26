from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView

from .forms import DemandeOffrePersonnaliseeForm
from .models import DemandeOffrePersonnalisee, DomaineIntervention, ReferenceClient


class SurMesureView(CreateView):
    """Page Formations sur mesure — présentation, méthodologie, domaines, références + formulaire."""

    model = DemandeOffrePersonnalisee
    form_class = DemandeOffrePersonnaliseeForm
    template_name = "sur_mesure/page.html"
    success_url = reverse_lazy("sur_mesure:merci")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["request"] = self.request
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["domaines"] = DomaineIntervention.objects.all()
        context["references"] = ReferenceClient.objects.all()
        return context

    def form_valid(self, form):
        messages.success(self.request, "Votre demande a été transmise à l'équipe CLEAR FA Academy.")
        return super().form_valid(form)


class SurMesureMerciView(TemplateView):
    template_name = "sur_mesure/merci.html"

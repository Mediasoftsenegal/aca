from django.utils import timezone
from django.views.generic import TemplateView

from core.models import Temoignage

from .models import AlumniMembre, EvenementAlumni, OpportuniteAlumni


class AlumniView(TemplateView):
    """Page Alumni — communauté de pratique, témoignages, opportunités, événements."""

    template_name = "alumni/liste.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        maintenant = timezone.now()
        context.update({
            "membres": AlumniMembre.objects.filter(publie=True).select_related("formation_suivie")[:24],
            "temoignages": Temoignage.objects.filter(publie=True, contexte__in=["alumni", "les_deux"]),
            "opportunites": OpportuniteAlumni.objects.filter(publie=True),
            "evenements_a_venir": EvenementAlumni.objects.filter(publie=True, date_debut__gte=maintenant).order_by("date_debut"),
            "evenements_passes": EvenementAlumni.objects.filter(publie=True, date_debut__lt=maintenant).order_by("-date_debut")[:6],
        })
        return context

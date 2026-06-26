from django.db.models import Q
from django.views.generic import DetailView, ListView

from .models import Formateur


class FormateurListView(ListView):
    """Page Formateurs — présentation sous forme de fiches."""

    model = Formateur
    template_name = "formateurs/liste.html"
    context_object_name = "formateurs"
    paginate_by = 12

    def get_queryset(self):
        qs = Formateur.objects.filter(actif=True)
        q = self.request.GET.get("q", "").strip()
        if q:
            qs = qs.filter(
                Q(nom__icontains=q) | Q(prenom__icontains=q) | Q(expertises__icontains=q) | Q(fonction_titre__icontains=q)
            )
        return qs


class FormateurDetailView(DetailView):
    """Fiche formateur — photo, biographie, expertise, publications, formations dispensées."""

    model = Formateur
    template_name = "formateurs/detail.html"
    context_object_name = "formateur"

    def get_queryset(self):
        return Formateur.objects.filter(actif=True).prefetch_related("publications", "formations")

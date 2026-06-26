from django.db.models import Q
from django.views.generic import DetailView, ListView

from .models import CategorieRessource, Ressource


class RessourceListView(ListView):
    """Page Ressources — catégories (guides, webinaires, études de cas, présentations, outils) + recherche."""

    model = Ressource
    template_name = "ressources/liste.html"
    context_object_name = "ressources"
    paginate_by = 12

    def get_queryset(self):
        qs = Ressource.objects.filter(publie=True).select_related("categorie")
        q = self.request.GET.get("q", "").strip()
        if q:
            qs = qs.filter(Q(titre__icontains=q) | Q(description__icontains=q) | Q(auteur_ou_source__icontains=q))
        categorie_slug = self.request.GET.get("categorie")
        if categorie_slug:
            qs = qs.filter(categorie__slug=categorie_slug)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = CategorieRessource.objects.all()
        context["categorie_active"] = self.request.GET.get("categorie", "")
        context["q"] = self.request.GET.get("q", "")
        return context


class RessourceDetailView(DetailView):
    model = Ressource
    template_name = "ressources/detail.html"
    context_object_name = "ressource"

    def get_queryset(self):
        return Ressource.objects.filter(publie=True)

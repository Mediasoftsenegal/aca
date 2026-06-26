from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView

from .models import Formation, Pays, Theme


class FormationListView(ListView):
    """Page Formations — recherche, filtres (thème, modalité, durée, pays) et catégories."""

    model = Formation
    template_name = "formations/liste.html"
    context_object_name = "formations"
    paginate_by = 9

    DUREE_TRANCHES = [
        ("courte", "1 à 2 jours", (1, 2)),
        ("moyenne", "3 à 5 jours", (3, 5)),
        ("longue", "6 jours et plus", (6, 999)),
    ]

    def get_queryset(self):
        qs = Formation.objects.filter(publie=True).select_related("theme", "pays").order_by("date_debut")

        q = self.request.GET.get("q", "").strip()
        if q:
            qs = qs.filter(Q(titre__icontains=q) | Q(description__icontains=q) | Q(resume__icontains=q))

        theme_slug = self.request.GET.get("theme")
        if theme_slug:
            qs = qs.filter(theme__slug=theme_slug)

        modalite = self.request.GET.get("modalite")
        if modalite:
            qs = qs.filter(modalite=modalite)

        pays_id = self.request.GET.get("pays")
        if pays_id:
            qs = qs.filter(pays_id=pays_id)

        duree = self.request.GET.get("duree")
        for code, _label, (mini, maxi) in self.DUREE_TRANCHES:
            if duree == code:
                qs = qs.filter(duree_jours__gte=mini, duree_jours__lte=maxi)

        statut = self.request.GET.get("statut")
        if statut:
            qs = qs.filter(statut=statut)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "themes": Theme.objects.all(),
            "pays_liste": Pays.objects.all(),
            "tranches_duree": self.DUREE_TRANCHES,
            "filtres_actifs": {
                "q": self.request.GET.get("q", ""),
                "theme": self.request.GET.get("theme", ""),
                "modalite": self.request.GET.get("modalite", ""),
                "pays": self.request.GET.get("pays", ""),
                "duree": self.request.GET.get("duree", ""),
                "statut": self.request.GET.get("statut", ""),
            },
            "modalite_choices": Formation.MODALITE_CHOICES,
            "statut_choices": Formation.STATUT_CHOICES,
        })
        return context


class FormationDetailView(DetailView):
    """Page Fiche formation — en-tête, présentation, programme, formateurs, documents, inscription."""

    model = Formation
    template_name = "formations/detail.html"
    context_object_name = "formation"

    def get_queryset(self):
        return Formation.objects.filter(publie=True).select_related("theme", "pays").prefetch_related(
            "formateurs", "documents"
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        formation = self.object
        context["programme_lignes"] = [
            ligne.strip() for ligne in formation.programme_detaille.splitlines() if ligne.strip()
        ]
        context["formations_similaires"] = (
            Formation.objects.filter(publie=True, theme=formation.theme)
            .exclude(pk=formation.pk)
            .order_by("date_debut")[:3]
        )
        return context

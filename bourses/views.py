from django.views.generic import DetailView, ListView

from .models import Bourse


class BourseListView(ListView):
    """Page Bourses — bourses disponibles, conditions, calendrier."""

    model = Bourse
    template_name = "bourses/liste.html"
    context_object_name = "bourses"

    def get_queryset(self):
        return Bourse.objects.filter(publie=True).select_related("formation_associee")


class BourseDetailView(DetailView):
    model = Bourse
    template_name = "bourses/detail.html"
    context_object_name = "bourse"

    def get_queryset(self):
        return Bourse.objects.filter(publie=True)

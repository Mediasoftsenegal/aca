from django.views.generic import TemplateView

from .models import Certification, ParcoursCertifiant


class CertificationsView(TemplateView):
    """Page Certifications — attestations, certificats, crédits capitalisables, parcours certifiants."""

    template_name = "certifications/liste.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["attestations"] = Certification.objects.filter(type_certification="attestation")
        context["certificats"] = Certification.objects.filter(type_certification="certificat")
        context["parcours"] = ParcoursCertifiant.objects.filter(publie=True).prefetch_related("formations")
        return context

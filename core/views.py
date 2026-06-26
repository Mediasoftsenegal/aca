from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.generic import FormView, TemplateView

from . import captcha

from formations.models import Formation

from .forms import ContactForm
from .models import AtoutCLEAR, ChiffreCle, Partenaire, Temoignage


class HomeView(TemplateView):
    """Page d'accueil — bannière, chiffres clés, formations à venir, atouts, témoignages, partenaires."""

    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        aujourdhui = timezone.localdate()

        formations_qs = (
            Formation.objects.filter(publie=True, date_debut__gte=aujourdhui)
            .select_related("theme", "pays")
            .order_by("date_debut")
        )
        formations_a_la_une = list(formations_qs.filter(mise_en_avant=True)[:6])
        if len(formations_a_la_une) < 3:
            ids_deja_pris = [f.id for f in formations_a_la_une]
            complement = list(formations_qs.exclude(id__in=ids_deja_pris)[: 6 - len(formations_a_la_une)])
            formations_a_la_une += complement

        context.update({
            "chiffres_cles": ChiffreCle.objects.all(),
            "formations_a_la_une": formations_a_la_une,
            "atouts": AtoutCLEAR.objects.filter(actif=True),
            "temoignages": Temoignage.objects.filter(publie=True, contexte__in=["accueil", "les_deux"]),
            "partenaires": Partenaire.objects.filter(actif=True),
        })
        return context


class ContactView(FormView):
    """Page Contact — formulaire envoyé à l'équipe CLEAR FA Academy."""

    template_name = "core/contact.html"
    form_class = ContactForm
    success_url = "/contact/?envoye=1"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["request"] = self.request
        return kwargs

    def form_valid(self, form):
        form.save()
        messages.success(
            self.request,
            "Votre message a bien été envoyé. L'équipe CLEAR FA Academy vous répondra dans les meilleurs délais.",
        )
        return super().form_valid(form)


def robots_txt(request):
    contenu = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /admin/\n\n"
        "Sitemap: {}/sitemap.xml\n"
    ).format(request.build_absolute_uri("/").rstrip("/"))
    return HttpResponse(contenu, content_type="text/plain")


def captcha_image(request):
    """
    Génère une nouvelle image de vérification humaine (captcha) et stocke le
    code attendu en session. Appelée par la balise <img> des formulaires, et
    ré-appelée à chaque clic sur « Actualiser le code ».
    """
    code = captcha.generer_code()
    request.session["captcha_code"] = code
    request.session.modified = True
    image_bytes = captcha.generer_image(code)
    response = HttpResponse(image_bytes, content_type="image/png")
    response["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response["Pragma"] = "no-cache"
    return response

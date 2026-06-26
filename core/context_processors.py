from django.conf import settings as django_settings

from .models import SiteConfiguration


def site_globals(request):
    """Rend la configuration du site et les menus disponibles dans tous les templates."""
    return {
        "site_config": SiteConfiguration.get_solo(),
        "SITE_NAME": django_settings.SITE_NAME,
        "PARENT_SITE_URL": django_settings.PARENT_SITE_URL,
    }

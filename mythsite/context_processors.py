from django.conf import settings


def site_css(request):
    """Return SITE_CSS to be used in templates via {{ SITE_CSS }}"""
    return {"SITE_CSS": getattr(settings, "SITE_CSS", "")}

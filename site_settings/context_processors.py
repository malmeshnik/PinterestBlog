from .models import SiteSettings

def site_settings(request):
    try:
        settings = SiteSettings.objects.get()
    except SiteSettings.DoesNotExist:
        settings = None
    return {
        'site_settings': settings
    }

from site_settings.models import SiteSettings

def google_analytics(request):
    try:
        settings = SiteSettings.objects.get()
        return {'ga_tracking_id': settings.ga_tracking_id}
    except SiteSettings.DoesNotExist:
        return {}

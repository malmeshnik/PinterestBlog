from django import template
from categories.models import Category
from site_settings.models import SiteSettings

register = template.Library()

@register.simple_tag
def get_categories():
    """Returns all categories for use in navigation/sidebar."""
    return Category.objects.all()

@register.simple_tag
def get_site_settings():
    """Returns the singleton SiteSettings object."""
    return SiteSettings.objects.first()

from django.db import models
from django.core.exceptions import ValidationError

class SiteSettings(models.Model):
    site_name = models.CharField(max_length=255, default="Pinterest Blog")
    primary_color = models.CharField(max_length=7, default="#E60023") # Pinterest Red
    secondary_color = models.CharField(max_length=7, default="#000000")
    font_family = models.CharField(max_length=100, default="Arial, sans-serif")
    posts_per_page = models.PositiveIntegerField(default=12)
    show_popular_posts = models.BooleanField(default=True)
    show_featured_posts = models.BooleanField(default=True)

    # Analytics
    ga_tracking_id = models.CharField(max_length=50, blank=True, null=True, help_text="GA4 Tracking ID (e.g., G-XXXXXXXXXX)")

    # Homepage layout toggles (can be expanded)
    show_latest_section = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def save(self, *args, **kwargs):
        if not self.pk and SiteSettings.objects.exists():
            raise ValidationError("There can be only one SiteSettings instance")
        return super().save(*args, **kwargs)

    def __str__(self):
        return "Global Site Settings"

class HomepageSection(models.Model):
    SECTION_TYPES = [
        ('latest', 'Latest Posts'),
        ('popular', 'Popular Posts'),
        ('featured', 'Featured Posts'),
    ]
    name = models.CharField(max_length=50, choices=SECTION_TYPES)
    is_enabled = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.get_name_display()} Section"

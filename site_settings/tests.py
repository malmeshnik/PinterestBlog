from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import SiteSettings

class SiteSettingsSingletonTest(TestCase):
    def test_cannot_create_two_instances(self):
        SiteSettings.objects.create(site_name="Test Blog")

        with self.assertRaises(ValidationError):
            SiteSettings.objects.create(site_name="Second Blog")

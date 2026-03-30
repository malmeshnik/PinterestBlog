import os
import django
from django.utils.text import slugify

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pinterest_blog.settings')
django.setup()

from posts.models import Post
from categories.models import Category
from site_settings.models import SiteSettings

def populate():
    # Site Settings
    SiteSettings.objects.get_or_create(
        site_name="Pinterest SEO Blog",
        primary_color="#E60023",
        ga_tracking_id="G-TEST12345"
    )

    # Categories
    cat1, _ = Category.objects.get_or_create(name="Home Decor", slug="home-decor")
    cat2, _ = Category.objects.get_or_create(name="Tech Hacks", slug="tech-hacks")

    # Posts
    Post.objects.get_or_create(
        title="10 Minimalist Living Room Ideas",
        slug="10-minimalist-living-room-ideas",
        content_markdown="# Minimalist Decor\nHere are some ideas for your living room.\n\n1. Use neutral colors.\n2. Less is more.",
        excerpt="Discover the best minimalist living room ideas for your home.",
        category=cat1,
        status='published',
        focus_keyword="minimalist living room",
        meta_description="Looking for minimalist living room ideas? Check out our top 10 tips for a clean and modern home."
    )

    Post.objects.get_or_create(
        title="How to optimize Django for SEO",
        slug="how-to-optimize-django-seo",
        content_markdown="# Django SEO\nOptimizing Django is easy.\n\n- Pre-render HTML\n- Use meta tags.",
        excerpt="Master Django SEO with our expert guide.",
        category=cat2,
        status='published',
        focus_keyword="Django SEO",
        meta_description="Learn how to optimize your Django blog for search engines and Pinterest traffic."
    )

if __name__ == "__main__":
    populate()

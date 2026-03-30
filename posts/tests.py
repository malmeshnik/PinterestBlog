from django.test import TestCase
from django.utils.text import slugify
from categories.models import Category
from posts.models import Post
from seo.models import SEOResult

class PostSEOTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Tech", slug="tech")

    def test_post_save_renders_html_and_scores_seo(self):
        post = Post.objects.create(
            title="How to learn Django in 2024",
            slug="how-to-learn-django-2024",
            content_markdown="# Django Guide\nLearn Django here.",
            category=self.category,
            focus_keyword="Django",
            meta_description="Learn how to master Django in 2024 with this comprehensive guide."
        )

        self.assertTrue(post.content_html.startswith("<h1>Django Guide</h1>"))
        self.assertGreater(post.seo_score, 0)
        self.assertTrue(SEOResult.objects.filter(post=post).exists())

    def test_seo_analyzer_recommendations(self):
        # Post with poor SEO
        post = Post.objects.create(
            title="Short",
            slug="short",
            content_markdown="too short",
            category=self.category
            # missing focus keyword, meta description, etc.
        )

        seo_result = SEOResult.objects.get(post=post)
        self.assertIn("No focus keyword defined", seo_result.recommendations)
        self.assertIn("Meta description is missing", seo_result.recommendations)
        self.assertLess(post.seo_score, 50)

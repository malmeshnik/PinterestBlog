from django.db import models
from django.utils import timezone
from categories.models import Category
from tags.models import Tag

class Post(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
    )

    title = models.CharField(max_length=255, db_index=True)
    slug = models.SlugField(max_length=255, unique=True, db_index=True)
    content_markdown = models.TextField()
    content_html = models.TextField(blank=True, editable=False)
    excerpt = models.TextField(blank=True)
    featured_image = models.ImageField(upload_to='posts/%Y/%m/%d/', blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    publish_date = models.DateTimeField(default=timezone.now, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts', db_index=True)
    tags = models.ManyToManyField(Tag, related_name='posts', blank=True)

    views_count = models.PositiveIntegerField(default=0, db_index=True)
    is_featured = models.BooleanField(default=False, db_index=True)

    # SEO fields
    focus_keyword = models.CharField(max_length=100, blank=True)
    meta_title = models.CharField(max_length=255, blank=True)
    meta_description = models.TextField(blank=True)
    keywords = models.CharField(max_length=255, blank=True, help_text="Comma-separated keywords")
    canonical_url = models.URLField(blank=True)

    # SEO Score (cached)
    seo_score = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-publish_date']
        indexes = [
            # Compound indexes if necessary, though single field indexes cover most requirements here
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        from core.utils import convert_markdown_to_html
        from seo.services import SEOAnalyzer
        from seo.models import SEOResult

        # Pre-render HTML
        self.content_html = convert_markdown_to_html(self.content_markdown)

        super().save(*args, **kwargs)

        # SEO Scoring logic
        analyzer = SEOAnalyzer(self)
        score, recommendations = analyzer.analyze()

        # Store SEO score on the model for easy access
        Post.objects.filter(pk=self.pk).update(seo_score=score)
        self.seo_score = score

        # Save SEO result object for recommendations
        SEOResult.objects.update_or_create(
            post=self,
            defaults={
                'score': score,
                'recommendations': recommendations
            }
        )

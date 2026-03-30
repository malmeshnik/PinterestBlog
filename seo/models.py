from django.db import models

class SEOResult(models.Model):
    post = models.OneToOneField('posts.Post', on_delete=models.CASCADE, related_name='seo_result')
    score = models.PositiveIntegerField(default=0)
    recommendations = models.JSONField(default=list)
    last_analyzed = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"SEO Result for {self.post.title}"

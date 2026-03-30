from django.db.models import Q
from django.db import connection
from posts.models import Post

class SearchService:
    @staticmethod
    def search(query):
        if not query:
            return Post.objects.none()

        # Determine whether to use PostgreSQL full-text search or fallback to icontains
        if connection.vendor == 'postgresql':
            from django.contrib.postgres.search import SearchVector
            return Post.objects.annotate(
                search=SearchVector('title', 'content_markdown')
            ).filter(search=query, status='published')

        # SQLite/Other fallback: simple icontains
        return Post.objects.filter(
            Q(title__icontains=query) |
            Q(content_markdown__icontains=query)
        ).filter(status='published').distinct()

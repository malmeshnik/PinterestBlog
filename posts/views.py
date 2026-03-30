from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.db import models
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from posts.models import Post
from categories.models import Category
from tags.models import Tag
from core.search import SearchService
from site_settings.models import HomepageSection

@method_decorator(cache_page(60 * 15), name='dispatch') # Cache for 15 mins
class HomepageView(ListView):
    template_name = 'homepage.html'
    context_object_name = 'latest_posts'

    def get_queryset(self):
        return Post.objects.filter(status='published').select_related('category').prefetch_related('tags')[:10]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['popular_posts'] = Post.objects.filter(status='published').order_by('-views_count')[:5]
        context['featured_posts'] = Post.objects.filter(status='published', is_featured=True)[:5]
        context['sections'] = HomepageSection.objects.filter(is_enabled=True).order_by('order')
        return context

@method_decorator(cache_page(60 * 15), name='dispatch')
class CategoryPostListView(ListView):
    template_name = 'category_posts.html'
    context_object_name = 'posts'
    paginate_by = 12

    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs['slug'])
        return Post.objects.filter(category=self.category, status='published').select_related('category')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.category
        return context

class TagPostListView(ListView):
    template_name = 'tag_posts.html'
    context_object_name = 'posts'
    paginate_by = 12

    def get_queryset(self):
        self.tag = get_object_or_404(Tag, slug=self.kwargs['slug'])
        return Post.objects.filter(tags=self.tag, status='published').select_related('category')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tag'] = self.tag
        return context

class PostDetailView(DetailView):
    model = Post
    template_name = 'post_detail.html'
    context_object_name = 'post'

    def get_queryset(self):
        return Post.objects.filter(status='published').select_related('category').prefetch_related('tags')

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        # Simple view count increment - should ideally be async or throttled
        Post.objects.filter(pk=obj.pk).update(views_count=models.F('views_count') + 1)
        obj.refresh_from_db()
        return obj

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_posts'] = Post.objects.filter(
            category=self.object.category, status='published'
        ).exclude(pk=self.object.pk)[:3]
        return context

class SearchView(ListView):
    template_name = 'search_results.html'
    context_object_name = 'posts'
    paginate_by = 12

    def get_queryset(self):
        query = self.request.GET.get('q')
        return SearchService.search(query)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q')
        return context

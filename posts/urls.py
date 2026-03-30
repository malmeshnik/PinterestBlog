from django.urls import path
from .views import HomepageView, CategoryPostListView, TagPostListView, PostDetailView, SearchView

urlpatterns = [
    path('', HomepageView.as_view(), name='homepage'),
    path('category/<slug:slug>/', CategoryPostListView.as_view(), name='category_posts'),
    path('tag/<slug:slug>/', TagPostListView.as_view(), name='tag_posts'),
    path('post/<slug:slug>/', PostDetailView.as_view(), name='post_detail'),
    path('search/', SearchView.as_view(), name='search'),
]

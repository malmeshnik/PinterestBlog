from django.urls import path
from .views import post_preview

urlpatterns = [
    path('post/<int:post_id>/', post_preview, name='preview_post'),
]

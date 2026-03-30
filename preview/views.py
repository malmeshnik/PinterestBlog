from django.shortcuts import render, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from posts.models import Post

@staff_member_required
def post_preview(request, post_id):
    # Preview can show draft posts too
    post = get_object_or_404(Post, pk=post_id)

    # Render with same template as frontend PostDetailView
    return render(request, 'post_detail.html', {
        'post': post,
        'is_preview': True,
        'related_posts': Post.objects.filter(category=post.category).exclude(pk=post.pk)[:3]
    })

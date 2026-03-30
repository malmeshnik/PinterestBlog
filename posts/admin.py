from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import Post
from seo.models import SEOResult

class SEOResultInline(admin.StackedInline):
    model = SEOResult
    readonly_fields = ('score', 'recommendations_list')
    can_delete = False
    extra = 0

    def recommendations_list(self, obj):
        if not obj.recommendations:
            return "No recommendations."

        items = "".join([f"<li>{rec}</li>" for rec in obj.recommendations])
        return format_html("<ul>{}</ul>", items)
    recommendations_list.short_description = "Recommendations"

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'publish_date', 'seo_score_display')
    list_filter = ('status', 'category', 'is_featured')
    search_fields = ('title', 'content_markdown')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [SEOResultInline]

    fieldsets = (
        ('Actions', {
            'fields': ('preview_button',),
        }),
        ('Content', {
            'fields': ('title', 'slug', 'content_markdown', 'excerpt', 'featured_image', 'status', 'publish_date', 'category', 'tags', 'is_featured')
        }),
        ('SEO', {
            'fields': ('focus_keyword', 'meta_title', 'meta_description', 'keywords', 'canonical_url', 'google_snippet_preview')
        }),
    )
    readonly_fields = ('google_snippet_preview', 'seo_score_display', 'preview_button')

    def seo_score_display(self, obj):
        color = 'red'
        if obj.seo_score >= 80:
            color = 'green'
        elif obj.seo_score >= 50:
            color = 'orange'

        return format_html(
            '<span style="color: {}; font-weight: bold;">{} / 100</span>',
            color, obj.seo_score
        )
    seo_score_display.short_description = 'SEO Score'

    def google_snippet_preview(self, obj):
        if not obj.pk:
             return "Preview will be available after saving."
        title = obj.meta_title or obj.title
        description = obj.meta_description or "Please provide a meta description."
        domain = "example.com" # Should be dynamic in production
        url = f"https://{domain}/post/{obj.slug}/"

        return format_html(
            '<div style="font-family: Arial, sans-serif; max-width: 600px; padding: 10px; border: 1px solid #dfe1e5; border-radius: 8px;">'
            '<div style="font-size: 14px; color: #202124; margin-bottom: 2px;">{}</div>'
            '<div style="font-size: 20px; color: #1a0dab; margin-bottom: 4px; text-decoration: none;">{}</div>'
            '<div style="font-size: 14px; color: #4d5156; line-height: 1.58;">{}</div>'
            '</div>',
            url, title, description
        )
    google_snippet_preview.short_description = 'Google Snippet Preview'

    def preview_button(self, obj):
        if not obj.pk:
            return "Save the post first to see the preview button."
        url = reverse('preview_post', args=[obj.pk])
        return format_html('<a class="button" href="{}" target="_blank">Live Preview</a>', url)
    preview_button.short_description = 'Actions'

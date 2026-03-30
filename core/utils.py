import markdown
import bleach
from django.utils.safestring import mark_safe

def convert_markdown_to_html(md_text):
    """
    Converts markdown to HTML and sanitizes it.
    Uses 'extra', 'codehilite', and 'toc' extensions.
    """
    if not md_text:
        return ""

    # Convert markdown to HTML
    html_content = markdown.markdown(
        md_text,
        extensions=['extra', 'codehilite', 'toc']
    )

    # Sanitize HTML
    allowed_tags = [
        'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
        'ul', 'ol', 'li', 'strong', 'em', 'blockquote',
        'code', 'pre', 'a', 'img', 'br', 'hr',
        'table', 'thead', 'tbody', 'tr', 'th', 'td'
    ]
    allowed_attrs = {
        'a': ['href', 'title', 'target', 'rel'],
        'img': ['src', 'alt', 'title', 'width', 'height'],
        'code': ['class'],
        'pre': ['class'],
    }

    clean_html = bleach.clean(
        html_content,
        tags=allowed_tags,
        attributes=allowed_attrs,
        strip=True
    )

    return clean_html

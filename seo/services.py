import re
from bs4 import BeautifulSoup
from django.utils.text import slugify

class SEOAnalyzer:
    def __init__(self, post):
        self.post = post
        self.score = 0
        self.recommendations = []
        self.html_content = post.content_html
        self.soup = BeautifulSoup(self.html_content, 'html.parser')

    def analyze(self):
        self.score = 100

        self.check_title_length()
        self.check_meta_description_length()
        self.check_focus_keyword_in_title()
        self.check_focus_keyword_in_slug()
        self.check_focus_keyword_in_content()
        self.check_keyword_density()
        self.check_internal_links()
        self.check_image_alt_tags()

        # Ensure score is within 0-100
        self.score = max(0, min(100, self.score))
        return self.score, self.recommendations

    def add_recommendation(self, text, deduction):
        self.recommendations.append(text)
        self.score -= deduction

    def check_title_length(self):
        length = len(self.post.title)
        if length < 30:
            self.add_recommendation("Title is too short (min 30 characters recommended)", 10)
        elif length > 60:
            self.add_recommendation("Title is too long (max 60 characters recommended for SERP)", 5)

    def check_meta_description_length(self):
        length = len(self.post.meta_description)
        if length == 0:
            self.add_recommendation("Meta description is missing", 20)
        elif length < 120:
            self.add_recommendation("Meta description is too short (min 120 characters recommended)", 10)
        elif length > 160:
            self.add_recommendation("Meta description is too long (max 160 characters recommended)", 5)

    def check_focus_keyword_in_title(self):
        if not self.post.focus_keyword:
            self.add_recommendation("No focus keyword defined", 15)
            return

        if self.post.focus_keyword.lower() not in self.post.title.lower():
            self.add_recommendation(f"Focus keyword '{self.post.focus_keyword}' not found in the title", 10)

    def check_focus_keyword_in_slug(self):
        if not self.post.focus_keyword:
            return

        keyword_slug = slugify(self.post.focus_keyword)
        if keyword_slug not in self.post.slug:
            self.add_recommendation(f"Focus keyword '{self.post.focus_keyword}' not found in the slug", 10)

    def check_focus_keyword_in_content(self):
        if not self.post.focus_keyword:
            return

        text_content = self.soup.get_text().lower()
        if self.post.focus_keyword.lower() not in text_content:
            self.add_recommendation(f"Focus keyword '{self.post.focus_keyword}' not found in the content", 15)

    def check_keyword_density(self):
        if not self.post.focus_keyword:
            return

        text_content = self.soup.get_text().lower()
        words = re.findall(r'\w+', text_content)
        word_count = len(words)
        if word_count == 0:
            return

        keyword_count = text_content.count(self.post.focus_keyword.lower())
        density = (keyword_count / word_count) * 100

        if density < 0.5:
            self.add_recommendation(f"Keyword density is too low ({density:.2f}%). Aim for at least 0.5%", 10)
        elif density > 3.0:
            self.add_recommendation(f"Keyword density is too high ({density:.2f}%). Over-optimization risk (max 3%)", 10)

    def check_internal_links(self):
        links = self.soup.find_all('a', href=True)
        internal_links_count = 0

        # Simple internal link check: relative URLs or same host (mocked logic for now as we don't have host info easily here)
        # Assuming internal links start with '/' or include a common base if we had it.
        for link in links:
            href = link['href']
            if href.startswith('/') or href.startswith('#'):
                internal_links_count += 1
            # More sophisticated check could be added if we had the site's domain.

        if internal_links_count == 0:
            self.add_recommendation("No internal links found in the content", 10)

    def check_image_alt_tags(self):
        images = self.soup.find_all('img')
        missing_alt = 0
        for img in images:
            if not img.get('alt'):
                missing_alt += 1

        if missing_alt > 0:
            self.add_recommendation(f"{missing_alt} image(s) missing ALT tags", 5 * missing_alt)

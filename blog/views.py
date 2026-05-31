"""Public-facing views for the blog."""

from django.views.generic import TemplateView, ListView, DetailView
from django.db.models import Q
from .models import Article, Category


class LandingPageView(TemplateView):
    """Landing page with hero, featured articles, and CTA."""
    template_name = 'public/landing.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_articles'] = Article.objects.select_related('category')[:3]
        context['categories'] = Category.objects.all()
        return context


class AboutPageView(TemplateView):
    """About page."""
    template_name = 'public/about.html'


class ContactPageView(TemplateView):
    """Contact page."""
    template_name = 'public/contact.html'


class ArticleListView(ListView):
    """Article listing with search, category filter, and pagination."""
    model = Article
    template_name = 'public/article_list.html'
    context_object_name = 'articles'
    paginate_by = 6

    def get_queryset(self):
        queryset = Article.objects.select_related('category')
        # Search
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) | Q(content__icontains=query)
            )
        # Category filter
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['current_query'] = self.request.GET.get('q', '')
        context['current_category'] = self.request.GET.get('category', '')
        return context


class ArticleDetailView(DetailView):
    """Full article detail page."""
    model = Article
    template_name = 'public/article_detail.html'
    context_object_name = 'article'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_articles'] = Article.objects.filter(
            category=self.object.category
        ).exclude(pk=self.object.pk)[:3]
        return context

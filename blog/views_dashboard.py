"""Dashboard views – all protected by LoginRequiredMixin."""

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import (
    TemplateView, ListView, CreateView, UpdateView, DeleteView
)
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Article, Category
from .forms import ArticleForm, CategoryForm


# ─── Authentication ─────────────────────────────────────────────────────────

class DashboardLoginView(LoginView):
    """Custom login view for the dashboard."""
    template_name = 'dashboard/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('dashboard_home')


class DashboardLogoutView(LogoutView):
    """Logout and redirect to landing page."""
    next_page = reverse_lazy('landing')

    def get(self, request, *args, **kwargs):
        """Allow GET requests for logout (Django 5 requires POST by default)."""
        return self.post(request, *args, **kwargs)


# ─── Dashboard Home ─────────────────────────────────────────────────────────

class DashboardHomeView(LoginRequiredMixin, TemplateView):
    """Dashboard homepage with statistics."""
    template_name = 'dashboard/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_articles'] = Article.objects.count()
        context['total_categories'] = Category.objects.count()
        context['latest_articles'] = Article.objects.select_related('category')[:5]
        context['recently_updated'] = Article.objects.select_related('category').order_by('-updated_at')[:5]
        return context


# ─── Category CRUD ──────────────────────────────────────────────────────────

class DashboardCategoryListView(LoginRequiredMixin, ListView):
    """List all categories in the dashboard."""
    model = Category
    template_name = 'dashboard/category_list.html'
    context_object_name = 'categories'


class DashboardCategoryCreateView(LoginRequiredMixin, CreateView):
    """Create a new category."""
    model = Category
    form_class = CategoryForm
    template_name = 'dashboard/category_form.html'
    success_url = reverse_lazy('dashboard_category_list')

    def form_valid(self, form):
        messages.success(self.request, 'Category created successfully!')
        return super().form_valid(form)


class DashboardCategoryUpdateView(LoginRequiredMixin, UpdateView):
    """Update an existing category."""
    model = Category
    form_class = CategoryForm
    template_name = 'dashboard/category_form.html'
    success_url = reverse_lazy('dashboard_category_list')

    def form_valid(self, form):
        messages.success(self.request, 'Category updated successfully!')
        return super().form_valid(form)


class DashboardCategoryDeleteView(LoginRequiredMixin, DeleteView):
    """Delete a category."""
    model = Category
    template_name = 'dashboard/category_confirm_delete.html'
    success_url = reverse_lazy('dashboard_category_list')

    def form_valid(self, form):
        messages.success(self.request, 'Category deleted successfully!')
        return super().form_valid(form)


# ─── Article CRUD ───────────────────────────────────────────────────────────

class DashboardArticleListView(LoginRequiredMixin, ListView):
    """List all articles in the dashboard."""
    model = Article
    template_name = 'dashboard/article_list.html'
    context_object_name = 'articles'
    paginate_by = 10


class DashboardArticleCreateView(LoginRequiredMixin, CreateView):
    """Create a new article."""
    model = Article
    form_class = ArticleForm
    template_name = 'dashboard/article_form.html'
    success_url = reverse_lazy('dashboard_article_list')

    def form_valid(self, form):
        messages.success(self.request, 'Article created successfully!')
        return super().form_valid(form)


class DashboardArticleUpdateView(LoginRequiredMixin, UpdateView):
    """Update an existing article."""
    model = Article
    form_class = ArticleForm
    template_name = 'dashboard/article_form.html'
    success_url = reverse_lazy('dashboard_article_list')

    def form_valid(self, form):
        messages.success(self.request, 'Article updated successfully!')
        return super().form_valid(form)


class DashboardArticleDeleteView(LoginRequiredMixin, DeleteView):
    """Delete an article."""
    model = Article
    template_name = 'dashboard/article_confirm_delete.html'
    success_url = reverse_lazy('dashboard_article_list')

    def form_valid(self, form):
        messages.success(self.request, 'Article deleted successfully!')
        return super().form_valid(form)

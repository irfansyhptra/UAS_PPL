"""URL configuration for the blog app."""

from django.urls import path
from . import views, views_dashboard

urlpatterns = [
    # ── Public URLs ──────────────────────────────────────────────────────
    path('', views.LandingPageView.as_view(), name='landing'),
    path('about/', views.AboutPageView.as_view(), name='about'),
    path('contact/', views.ContactPageView.as_view(), name='contact'),
    path('articles/', views.ArticleListView.as_view(), name='article_list'),
    path('articles/<slug:slug>/', views.ArticleDetailView.as_view(), name='article_detail'),

    # ── Dashboard Authentication ─────────────────────────────────────────
    path('dashboard/login/', views_dashboard.DashboardLoginView.as_view(), name='dashboard_login'),
    path('dashboard/logout/', views_dashboard.DashboardLogoutView.as_view(), name='dashboard_logout'),

    # ── Dashboard Home ───────────────────────────────────────────────────
    path('dashboard/', views_dashboard.DashboardHomeView.as_view(), name='dashboard_home'),

    # ── Dashboard Categories ─────────────────────────────────────────────
    path('dashboard/categories/', views_dashboard.DashboardCategoryListView.as_view(), name='dashboard_category_list'),
    path('dashboard/categories/create/', views_dashboard.DashboardCategoryCreateView.as_view(), name='dashboard_category_create'),
    path('dashboard/categories/<int:pk>/edit/', views_dashboard.DashboardCategoryUpdateView.as_view(), name='dashboard_category_update'),
    path('dashboard/categories/<int:pk>/delete/', views_dashboard.DashboardCategoryDeleteView.as_view(), name='dashboard_category_delete'),

    # ── Dashboard Articles ───────────────────────────────────────────────
    path('dashboard/articles/', views_dashboard.DashboardArticleListView.as_view(), name='dashboard_article_list'),
    path('dashboard/articles/create/', views_dashboard.DashboardArticleCreateView.as_view(), name='dashboard_article_create'),
    path('dashboard/articles/<int:pk>/edit/', views_dashboard.DashboardArticleUpdateView.as_view(), name='dashboard_article_update'),
    path('dashboard/articles/<int:pk>/delete/', views_dashboard.DashboardArticleDeleteView.as_view(), name='dashboard_article_delete'),
]

from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    # Single unified dashboard view
    path('', views.UnifiedDashboardView.as_view(), name='dashboard'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    
    # Redirect legacy paths to the single page layout
    path('login/', RedirectView.as_view(url='/?tab=login', permanent=False), name='login'),
    path('register/', RedirectView.as_view(url='/?tab=register', permanent=False), name='register'),
    path('posts/', RedirectView.as_view(url='/', permanent=False), name='post_list'),
    path('posts/create/', views.create_post_view, name='create_post'),
]

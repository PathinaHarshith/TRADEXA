from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import DetailView
from django.contrib.auth import login as auth_login, authenticate
from django.contrib.auth.views import LogoutView
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

from .forms import UserRegistrationForm, PostForm
from .models import Post, User
from products_app.models import Product

class UnifiedDashboardView(View):
    """
    Unified Single-Page View for Tradexa.
    - If Guest: renders login and registration forms tabbed in one page.
    - If Authenticated: renders a unified dashboard featuring the profile card,
      quick microblog creator, real-time posts feed, and products catalog.
    """
    template_name = 'dashboard.html'

    def get(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            context = {
                'login_form': AuthenticationForm(),
                'register_form': UserRegistrationForm(),
                'active_tab': request.GET.get('tab', 'login'),
            }
            return render(request, 'registration/unified_auth.html', context)
        
        posts = Post.objects.select_related('user').all().order_by('-created_at')[:20]
        products = Product.objects.all().order_by('-id')[:20]
        
        context = {
            'posts': posts,
            'products': products,
            'post_form': PostForm(),
        }
        return render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        action = request.POST.get('action')
        
        if action == 'login':
            form = AuthenticationForm(request, data=request.POST)
            if form.is_valid():
                username = form.cleaned_data.get('username')
                password = form.cleaned_data.get('password')
                user = authenticate(username=username, password=password)
                if user is not None:
                    auth_login(request, user)
                    messages.success(request, f"Welcome back, {user.first_name}!")
                    return redirect('dashboard')
            
            messages.error(request, "Invalid username or password. Please try again.")
            context = {
                'login_form': form,
                'register_form': UserRegistrationForm(),
                'active_tab': 'login',
            }
            return render(request, 'registration/unified_auth.html', context)
            
        elif action == 'register':
            form = UserRegistrationForm(request.POST)
            if form.is_valid():
                user = form.save()
                auth_login(request, user)
                messages.success(request, f"Account created successfully for {user.username}! Welcome to Tradexa.")
                return redirect('dashboard')
            
            messages.error(request, "Please correct the registration errors below.")
            context = {
                'login_form': AuthenticationForm(),
                'register_form': form,
                'active_tab': 'register',
            }
            return render(request, 'registration/unified_auth.html', context)
            
        return redirect('dashboard')


@login_required(login_url='/')
def create_post_view(request):
    if request.method != 'POST':
        return redirect('dashboard')
    
    form = PostForm(request.POST)
    if form.is_valid():
        post = form.save(commit=False)
        post.user = request.user
        post.save()
        messages.success(request, "Your post was published successfully!")
        return redirect('dashboard')
    
    posts = Post.objects.select_related('user').all().order_by('-created_at')[:20]
    products = Product.objects.all().order_by('-id')[:20]
    context = {
        'posts': posts,
        'products': products,
        'post_form': form,
    }
    return render(request, 'dashboard.html', context)


class CustomLogoutView(LogoutView):
    """
    Standard Django LogoutView redirecting to login page.
    Supports GET requests for navigation logouts.
    """
    next_page = reverse_lazy('dashboard')
    http_method_names = ['get', 'post', 'options']

    def get(self, request, *args, **kwargs):
        from django.contrib.auth import logout as auth_logout
        auth_logout(request)
        messages.info(request, "You have been logged out.")
        return redirect(self.next_page)

    def post(self, request, *args, **kwargs):
        from django.contrib.auth import logout as auth_logout
        auth_logout(request)
        messages.info(request, "You have been logged out.")
        return redirect(self.next_page)

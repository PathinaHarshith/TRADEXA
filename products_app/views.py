from django.shortcuts import render, redirect
from django.views.generic import RedirectView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Product
from .forms import ProductForm

class ProductListView(RedirectView):
    """
    Redirects legacy products list view to the single-page dashboard.
    """
    url = '/'
    permanent = False


class ProductDetailView(DetailView):
    """
    Renders granular attributes (name, weight, price, creation date) for a single Product.
    """
    model = Product
    template_name = 'products_app/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    """
    Frontend view for admins to add new products with matching Tradexa layout.
    """
    model = Product
    form_class = ProductForm
    template_name = 'products_app/product_form.html'
    success_url = reverse_lazy('dashboard')

    def test_func(self):
        # Only users with staff status (ADMIN) can add products
        return self.request.user.is_staff

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            messages.error(self.request, "YOU'R NOT ADMIN SO YOU CAN'T ACCESS, TO ACCESS CREATE AN ADMIN ACCOUNT")
            return redirect('dashboard')
        return redirect('login')

    def form_valid(self, form):
        messages.success(self.request, f"Product '{form.cleaned_data['name']}' successfully added to the catalog!")
        return super().form_valid(form)


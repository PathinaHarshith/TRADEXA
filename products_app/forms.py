from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    """
    ModelForm for creating a new Product in the commercial catalog.
    Uses 'form-control' styling classes to align with the Tradexa design system.
    """
    class Meta:
        model = Product
        fields = ['name', 'weight', 'price']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter product name',
                'class': 'form-control',
            }),
            'weight': forms.NumberInput(attrs={
                'placeholder': 'Enter weight (in kg)',
                'class': 'form-control',
                'step': '0.01',
            }),
            'price': forms.NumberInput(attrs={
                'placeholder': 'Enter price ($)',
                'class': 'form-control',
                'step': '0.01',
            }),
        }

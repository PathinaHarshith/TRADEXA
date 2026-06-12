from django.contrib import admin
from .models import Product

class ProductAdmin(admin.ModelAdmin):
    """
    Custom ProductAdmin configuration for tracking product inventories
    persisted within the products_db database.
    """
    list_display = ('id', 'name', 'weight', 'price', 'created_at', 'updated_at')
    list_filter = ('created_at',)
    search_fields = ('name',)
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')

admin.site.register(Product, ProductAdmin)

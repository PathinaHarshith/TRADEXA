from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Post

# Configure admin header and title branding
admin.site.site_header = "Tradexa Technologies Admin"
admin.site.site_title = "Tradexa Admin Portal"
admin.site.index_title = "Welcome to Tradexa Dashboard"

class UserAdmin(BaseUserAdmin):
    """
    Custom UserAdmin layout mapping the fields of AbstractBaseUser
    to preserve secure password resetting and creation inside the dashboard.
    """
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-date_joined',)
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important Dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'first_name', 'last_name', 'password1', 'password2'),
        }),
    )

class PostAdmin(admin.ModelAdmin):
    """
    Custom PostAdmin configuration. The user selection leverages routing compatibility
    via allow_relation.
    """
    list_display = ('id', 'user', 'short_text', 'created_at', 'updated_at')
    search_fields = ('user__username', 'text')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')

    def short_text(self, obj):
        if len(obj.text) > 80:
            return obj.text[:80] + '...'
        return obj.text
    short_text.short_description = 'Text Preview'

# Register models in Admin
admin.site.register(User, UserAdmin)
admin.site.register(Post, PostAdmin)

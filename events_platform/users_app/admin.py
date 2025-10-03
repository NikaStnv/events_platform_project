from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from users_app.models import CustomUsers


class CustomUserAdmin(UserAdmin):
    model = CustomUsers  
    list_display = ('email', 'first_name', 'last_name', 'user_type', 'is_staff', 'is_active', 'created_at')
    list_filter = ('user_type', 'is_staff', 'is_active', 'created_at')
    search_fields = ('email', 'first_name', 'last_name')
    ordering = ('email',)
     
    readonly_fields = ('created_at', 'updated_at', 'last_login')
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'phone', 'date_of_birth')}), 
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('User type', {'fields': ('user_type',)}),
        ('Important dates', {'fields': ('created_at', 'updated_at', 'last_login')}),  
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'phone', 'password1', 'password2', 'user_type', 'is_staff', 'is_active')
        }),
    )

admin.site.register(CustomUsers, CustomUserAdmin)

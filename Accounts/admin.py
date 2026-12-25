from django.contrib import admin

# Register your models here.
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # Columns shown in the main Users list table
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'phone_number', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser', 'is_active')

    # Add your custom fields ('role' and 'phone_number') when editing an existing user
    fieldsets = UserAdmin.fieldsets + (
        ('PARKR Profile', {'fields': ('role', 'phone_number')}),
    )

    # Add your custom fields when creating a new user inside /admin
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('PARKR Profile', {'fields': ('role', 'phone_number')}),
    )
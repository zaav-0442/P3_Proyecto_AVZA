from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model

# Register your models here.

User = get_user_model()

class CustomUserAdmin (UserAdmin):
    fieldsets = (
        (None, {'fields':('username', 'password')}),
        ('Informacion Personal', {'fields':('first_name', 'last_name', 'email')}),
        ('Permisos', {'fields':('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Fechas Importantes', {'fields':('last_login', 'date_joined')})
    )
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Rol, Usuario


@admin.register(Rol)
class RolAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')
    search_fields = ('nombre',)
    list_display_links = ('nombre',)


@admin.register(Usuario)
class UsuarioAdmin(BaseUserAdmin):
    list_display = ('usuario_rut', 'primer_nombre', 'apellido_paterno', 'email', 'rol', 'is_active', 'is_staff')
    list_filter = ('rol', 'is_active', 'is_staff', 'is_superuser')
    search_fields = ('usuario_rut', 'primer_nombre', 'apellido_paterno', 'apellido_materno', 'email')
    ordering = ('apellido_paterno', 'primer_nombre')
    readonly_fields = ('date_joined', 'last_login')
    
    fieldsets = (
        (None, {'fields': ('usuario_rut', 'password')}),
        ('Información Personal', {
            'fields': ('primer_nombre', 'segundo_nombre', 'apellido_paterno', 'apellido_materno', 'email')
        }),
        ('Permisos y Roles', {
            'fields': ('rol', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Fechas Importantes', {
            'fields': ('last_login', 'date_joined')
        }),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('usuario_rut', 'primer_nombre', 'apellido_paterno', 'apellido_materno', 'email', 'rol', 'password1', 'password2'),
        }),
    )


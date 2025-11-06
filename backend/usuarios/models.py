"""
Modelos para el sistema de usuarios y roles
"""
from django.db import models
from django.contrib.auth.models import AbstractUser, PermissionsMixin
from django.contrib.auth.base_user import BaseUserManager


class Rol(models.Model):
    """
    Modelo para los roles de usuario
    Ejemplos: Usuario Estándar, Administrador, Superadministrador
    """
    nombre = models.CharField(max_length=50, unique=True, verbose_name='Nombre del Rol')
    
    class Meta:
        verbose_name = 'Rol'
        verbose_name_plural = 'Roles'
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre


class UsuarioManager(BaseUserManager):
    """
    Manager personalizado para el modelo Usuario
    """
    use_in_migrations = True

    def create_user(self, usuario_rut, password=None, **extra_fields):
        """
        Crea y guarda un usuario con el RUT y contraseña dados
        """
        if not usuario_rut:
            raise ValueError('El RUT es obligatorio')
        
        user = self.model(usuario_rut=usuario_rut, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, usuario_rut, password=None, **extra_fields):
        """
        Crea y guarda un superusuario con el RUT y contraseña dados
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('El superusuario debe tener is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('El superusuario debe tener is_superuser=True.')

        # Asignar rol de Superadministrador por defecto si no se pasa uno
        if not extra_fields.get('rol'):
            rol, created = Rol.objects.get_or_create(nombre="Superadministrador")
            extra_fields['rol'] = rol

        return self.create_user(usuario_rut, password, **extra_fields)


class Usuario(AbstractUser, PermissionsMixin):
    """
    Modelo de usuario personalizado que usa RUT como identificador principal
    Extiende AbstractUser y PermissionsMixin para mantener compatibilidad con Django
    """
    username = None  # Campo eliminado, usamos usuario_rut en su lugar
    usuario_rut = models.CharField(
        max_length=12, 
        unique=True,
        primary_key=True,
        verbose_name='RUT',
        help_text='RUT del usuario (formato: 12345678-9)'
    )
    primer_nombre = models.CharField(max_length=50, verbose_name='Primer Nombre')
    segundo_nombre = models.CharField(
        max_length=50, 
        blank=True, 
        null=True,
        verbose_name='Segundo Nombre'
    )
    apellido_paterno = models.CharField(max_length=100, verbose_name='Apellido Paterno')
    apellido_materno = models.CharField(max_length=100, verbose_name='Apellido Materno')
    email = models.EmailField(unique=True, verbose_name='Correo Electrónico')
    rol = models.ForeignKey(
        Rol, 
        on_delete=models.CASCADE,
        verbose_name='Rol',
        help_text='Rol asignado al usuario'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Activo',
        help_text='Designa si este usuario debe ser tratado como activo. '
                  'Desmarca esto en lugar de eliminar la cuenta.'
    )
    date_joined = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Registro')
    last_login = models.DateTimeField(null=True, blank=True, verbose_name='Último Acceso')

    USERNAME_FIELD = 'usuario_rut'
    REQUIRED_FIELDS = ['primer_nombre', 'apellido_paterno', 'apellido_materno', 'email']

    objects = UsuarioManager()

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        ordering = ['apellido_paterno', 'primer_nombre']

    def __str__(self):
        return f"{self.primer_nombre} {self.apellido_paterno} {self.apellido_materno}".strip()
    
    def get_full_name(self):
        """
        Retorna el nombre completo del usuario incluyendo apellidos
        """
        nombres = f"{self.primer_nombre}"
        if self.segundo_nombre:
            nombres += f" {self.segundo_nombre}"
        return f"{nombres} {self.apellido_paterno} {self.apellido_materno}".strip()
    
    def get_short_name(self):
        """
        Retorna el nombre corto del usuario (solo primer nombre)
        """
        return self.primer_nombre
    
    @property
    def nombres_completos(self):
        """
        Propiedad para obtener solo los nombres (sin apellidos)
        """
        if self.segundo_nombre:
            return f"{self.primer_nombre} {self.segundo_nombre}"
        return self.primer_nombre
    
    def save(self, *args, **kwargs):
        """
        Guarda el usuario aplicando capitalización a los nombres
        """
        # Capitalizar nombres y apellidos
        if self.primer_nombre:
            self.primer_nombre = self.primer_nombre.strip().title()
        if self.segundo_nombre:
            self.segundo_nombre = self.segundo_nombre.strip().title()
        if self.apellido_paterno:
            self.apellido_paterno = self.apellido_paterno.strip().title()
        if self.apellido_materno:
            self.apellido_materno = self.apellido_materno.strip().title()
        
        super().save(*args, **kwargs)
    
    def es_superadministrador(self):
        """
        Verifica si el usuario tiene el rol de Superadministrador
        """
        return self.rol.nombre == "Superadministrador"
    
    def es_administrador(self):
        """
        Verifica si el usuario tiene el rol de Administrador
        """
        return self.rol.nombre == "Administrador"


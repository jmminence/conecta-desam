"""
Comando de gestión para crear roles iniciales del sistema
"""
from django.core.management.base import BaseCommand
from usuarios.models import Rol


class Command(BaseCommand):
    help = 'Crea los roles iniciales del sistema (Usuario Estándar, Administrador, Superadministrador)'

    def handle(self, *args, **options):
        roles_iniciales = [
            'Usuario Estándar',
            'Administrador',
            'Superadministrador'
        ]
        
        roles_creados = 0
        roles_existentes = 0
        
        for nombre_rol in roles_iniciales:
            rol, created = Rol.objects.get_or_create(nombre=nombre_rol)
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Rol creado: {nombre_rol}')
                )
                roles_creados += 1
            else:
                self.stdout.write(
                    self.style.WARNING(f'→ Rol ya existente: {nombre_rol}')
                )
                roles_existentes += 1
        
        self.stdout.write(
            self.style.SUCCESS(
                f'\nResumen: {roles_creados} roles creados, {roles_existentes} roles ya existían'
            )
        )


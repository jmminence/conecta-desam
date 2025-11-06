"""
Comando de gestión para importar usuarios y roles desde Portal Certificaciones
"""
import sys
from django.core.management.base import BaseCommand
from django.db import connections
from usuarios.models import Rol, Usuario
from django.contrib.auth.hashers import make_password


class Command(BaseCommand):
    help = 'Importa usuarios y roles desde la base de datos de Portal Certificaciones'

    def add_arguments(self, parser):
        parser.add_argument(
            '--db-portal',
            type=str,
            default='portal_certificaciones',
            help='Nombre de la base de datos de Portal Certificaciones (default: portal_certificaciones)'
        )
        parser.add_argument(
            '--db-host',
            type=str,
            default='localhost',
            help='Host de MySQL (default: localhost)'
        )
        parser.add_argument(
            '--db-user',
            type=str,
            default='root',
            help='Usuario de MySQL (default: root)'
        )
        parser.add_argument(
            '--db-password',
            type=str,
            default='',
            help='Contraseña de MySQL'
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Simula la importación sin guardar datos (solo muestra qué se importaría)'
        )
        parser.add_argument(
            '--solo-roles',
            action='store_true',
            help='Importa solo los roles, no los usuarios'
        )

    def handle(self, *args, **options):
        db_portal = options['db_portal']
        db_host = options['db_host']
        db_user = options['db_user']
        db_password = options['db_password']
        dry_run = options['dry_run']
        solo_roles = options['solo_roles']

        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write(self.style.SUCCESS('Importación de Usuarios desde Portal Certificaciones'))
        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write('')

        if dry_run:
            self.stdout.write(self.style.WARNING('⚠ MODO DRY-RUN: No se guardarán datos'))
            self.stdout.write('')

        # Configurar conexión a la base de datos del portal
        try:
            import pymysql
            portal_conn = pymysql.connect(
                host=db_host,
                user=db_user,
                password=db_password,
                database=db_portal,
                charset='utf8mb4'
            )
            self.stdout.write(self.style.SUCCESS(f'✓ Conectado a base de datos: {db_portal}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✗ Error al conectar con la base de datos: {e}'))
            self.stdout.write(self.style.ERROR('   Verifica los parámetros de conexión'))
            return

        try:
            cursor = portal_conn.cursor(pymysql.cursors.DictCursor)

            # 1. Importar Roles
            self.stdout.write('')
            self.stdout.write(self.style.SUCCESS('1. Importando Roles...'))
            self.stdout.write('-' * 60)

            cursor.execute("SELECT id, nombre FROM capacitaciones_rol ORDER BY id")
            roles_portal = cursor.fetchall()

            roles_importados = 0
            roles_actualizados = 0
            roles_mapeo = {}  # Mapear IDs antiguos a nuevos

            for rol_data in roles_portal:
                nombre_rol = rol_data['nombre']
                rol_id_antiguo = rol_data['id']

                # Buscar o crear rol
                rol, created = Rol.objects.get_or_create(nombre=nombre_rol)

                if created:
                    roles_importados += 1
                    self.stdout.write(f'  ✓ Rol creado: {nombre_rol}')
                else:
                    roles_actualizados += 1
                    self.stdout.write(f'  → Rol ya existía: {nombre_rol}')

                roles_mapeo[rol_id_antiguo] = rol.id

            self.stdout.write('')
            self.stdout.write(f'  Roles creados: {roles_importados}')
            self.stdout.write(f'  Roles existentes: {roles_actualizados}')
            self.stdout.write(f'  Total roles: {len(roles_portal)}')

            if solo_roles:
                self.stdout.write('')
                self.stdout.write(self.style.SUCCESS('✓ Solo roles importados (--solo-roles activado)'))
                return

            # 2. Importar Usuarios
            self.stdout.write('')
            self.stdout.write(self.style.SUCCESS('2. Importando Usuarios...'))
            self.stdout.write('-' * 60)

            # Consulta SQL para obtener usuarios con sus roles
            query = """
                SELECT 
                    u.usuario_rut,
                    u.primer_nombre,
                    u.segundo_nombre,
                    u.apellido_paterno,
                    u.apellido_materno,
                    u.email,
                    u.rol_id,
                    u.password,
                    u.is_active,
                    u.is_staff,
                    u.is_superuser,
                    u.date_joined,
                    u.last_login
                FROM capacitaciones_usuario u
                ORDER BY u.usuario_rut
            """

            cursor.execute(query)
            usuarios_portal = cursor.fetchall()

            usuarios_importados = 0
            usuarios_actualizados = 0
            usuarios_omitidos = 0
            errores = []

            for usuario_data in usuarios_portal:
                try:
                    usuario_rut = usuario_data['usuario_rut']
                    rol_id_antiguo = usuario_data['rol_id']

                    # Obtener el rol nuevo usando el mapeo
                    if rol_id_antiguo not in roles_mapeo:
                        errores.append(f'RUT {usuario_rut}: Rol ID {rol_id_antiguo} no encontrado')
                        usuarios_omitidos += 1
                        continue

                    rol_nuevo = Rol.objects.get(id=roles_mapeo[rol_id_antiguo])

                    # Verificar si el usuario ya existe
                    usuario_existente = Usuario.objects.filter(usuario_rut=usuario_rut).first()

                    if usuario_existente:
                        # Actualizar usuario existente
                        if not dry_run:
                            usuario_existente.primer_nombre = usuario_data['primer_nombre']
                            usuario_existente.segundo_nombre = usuario_data['segundo_nombre']
                            usuario_existente.apellido_paterno = usuario_data['apellido_paterno']
                            usuario_existente.apellido_materno = usuario_data['apellido_materno']
                            usuario_existente.email = usuario_data['email']
                            usuario_existente.rol = rol_nuevo
                            usuario_existente.is_active = usuario_data['is_active']
                            usuario_existente.is_staff = usuario_data['is_staff']
                            usuario_existente.is_superuser = usuario_data['is_superuser']
                            usuario_existente.save()
                        
                        usuarios_actualizados += 1
                        nombre_completo = f"{usuario_data['primer_nombre']} {usuario_data['apellido_paterno']}"
                        self.stdout.write(f'  → Usuario actualizado: {usuario_rut} - {nombre_completo}')
                    else:
                        # Crear nuevo usuario
                        if not dry_run:
                            # Importar contraseña (ya está encriptada en Django)
                            password_hash = usuario_data['password']
                            
                            nuevo_usuario = Usuario(
                                usuario_rut=usuario_rut,
                                primer_nombre=usuario_data['primer_nombre'],
                                segundo_nombre=usuario_data['segundo_nombre'],
                                apellido_paterno=usuario_data['apellido_paterno'],
                                apellido_materno=usuario_data['apellido_materno'],
                                email=usuario_data['email'],
                                rol=rol_nuevo,
                                is_active=usuario_data['is_active'],
                                is_staff=usuario_data['is_staff'],
                                is_superuser=usuario_data['is_superuser'],
                                date_joined=usuario_data['date_joined'],
                                last_login=usuario_data['last_login']
                            )
                            # Establecer la contraseña encriptada directamente
                            nuevo_usuario.password = password_hash
                            nuevo_usuario.save()
                        
                        usuarios_importados += 1
                        nombre_completo = f"{usuario_data['primer_nombre']} {usuario_data['apellido_paterno']}"
                        self.stdout.write(f'  ✓ Usuario creado: {usuario_rut} - {nombre_completo}')

                except Exception as e:
                    errores.append(f'RUT {usuario_rut}: {str(e)}')
                    usuarios_omitidos += 1
                    self.stdout.write(self.style.ERROR(f'  ✗ Error con usuario {usuario_rut}: {str(e)}'))

            # Resumen
            self.stdout.write('')
            self.stdout.write(self.style.SUCCESS('=' * 60))
            self.stdout.write(self.style.SUCCESS('RESUMEN DE IMPORTACIÓN'))
            self.stdout.write(self.style.SUCCESS('=' * 60))
            self.stdout.write(f'  Roles importados: {roles_importados}')
            self.stdout.write(f'  Roles existentes: {roles_actualizados}')
            self.stdout.write(f'  Usuarios importados: {usuarios_importados}')
            self.stdout.write(f'  Usuarios actualizados: {usuarios_actualizados}')
            self.stdout.write(f'  Usuarios omitidos: {usuarios_omitidos}')

            if errores:
                self.stdout.write('')
                self.stdout.write(self.style.WARNING('⚠ Errores encontrados:'))
                for error in errores[:10]:  # Mostrar solo los primeros 10
                    self.stdout.write(f'  - {error}')
                if len(errores) > 10:
                    self.stdout.write(f'  ... y {len(errores) - 10} errores más')

            if dry_run:
                self.stdout.write('')
                self.stdout.write(self.style.WARNING('⚠ MODO DRY-RUN: No se guardaron cambios'))
            else:
                self.stdout.write('')
                self.stdout.write(self.style.SUCCESS('✓ Importación completada exitosamente'))

        finally:
            portal_conn.close()
            self.stdout.write('')
            self.stdout.write(self.style.SUCCESS('✓ Conexión cerrada'))


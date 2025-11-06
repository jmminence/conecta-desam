# Sistema de Usuarios y Roles - Conecta DESAM

Este módulo implementa el sistema de gestión de usuarios y roles para el proyecto Conecta DESAM, similar al sistema utilizado en Portal Certificaciones.

## Características

- **Modelo de Usuario Personalizado**: Usa RUT como identificador principal en lugar de username
- **Sistema de Roles**: Implementación de roles (Usuario Estándar, Administrador, Superadministrador)
- **API REST**: Endpoints para gestionar usuarios y roles
- **Autenticación**: Sistema de login integrado

## Modelos

### Rol
Modelo que representa los roles del sistema:
- `nombre`: Nombre del rol (Usuario Estándar, Administrador, Superadministrador)

### Usuario
Modelo de usuario personalizado que extiende `AbstractUser`:
- `usuario_rut`: RUT del usuario (primary key, formato: 12345678-9)
- `primer_nombre`: Primer nombre
- `segundo_nombre`: Segundo nombre (opcional)
- `apellido_paterno`: Apellido paterno
- `apellido_materno`: Apellido materno
- `email`: Correo electrónico (único)
- `rol`: Relación ForeignKey con Rol
- `is_active`: Estado activo/inactivo
- `date_joined`: Fecha de registro
- `last_login`: Último acceso

## Instalación y Configuración

### 1. Aplicar Migraciones

```bash
cd backend
python manage.py makemigrations usuarios
python manage.py migrate
```

### 2. Crear Roles Iniciales

```bash
python manage.py crear_roles_iniciales
```

Esto creará los siguientes roles:
- Usuario Estándar
- Administrador
- Superadministrador

### 3. Crear Superusuario

```bash
python manage.py createsuperuser
```

Se te pedirá:
- RUT (formato: 12345678-9)
- Primer nombre
- Apellido paterno
- Apellido materno
- Email
- Contraseña

El superusuario se creará automáticamente con el rol "Superadministrador".

## API Endpoints

### Roles

- `GET /api/usuarios/roles/` - Listar todos los roles
- `GET /api/usuarios/roles/{id}/` - Obtener un rol específico
- `POST /api/usuarios/roles/` - Crear un nuevo rol (requiere autenticación)
- `PUT /api/usuarios/roles/{id}/` - Actualizar un rol (requiere autenticación)
- `DELETE /api/usuarios/roles/{id}/` - Eliminar un rol (requiere autenticación)

### Usuarios

- `GET /api/usuarios/usuarios/` - Listar todos los usuarios (requiere autenticación)
- `GET /api/usuarios/usuarios/{rut}/` - Obtener un usuario específico (requiere autenticación)
- `POST /api/usuarios/usuarios/` - Crear un nuevo usuario (requiere autenticación)
- `PUT /api/usuarios/usuarios/{rut}/` - Actualizar un usuario (requiere autenticación)
- `DELETE /api/usuarios/usuarios/{rut}/` - Eliminar un usuario (requiere autenticación)
- `GET /api/usuarios/usuarios/me/` - Obtener información del usuario autenticado
- `POST /api/usuarios/usuarios/login/` - Autenticar usuario (no requiere autenticación)

### Ejemplo de Login

```bash
curl -X POST http://localhost:8001/api/usuarios/usuarios/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "usuario_rut": "12345678-9",
    "password": "tu_contraseña"
  }'
```

## Uso en el Código

### Verificar Rol de Usuario

```python
from usuarios.models import Usuario

# En una vista o función
if request.user.es_superadministrador():
    # Código para superadministrador
    pass

if request.user.es_administrador():
    # Código para administrador
    pass

# Acceder al rol directamente
rol_nombre = request.user.rol.nombre
```

### Obtener Nombre Completo

```python
# Método 1: Usar el método get_full_name()
nombre_completo = usuario.get_full_name()

# Método 2: Usar la propiedad nombres_completos (solo nombres)
nombres = usuario.nombres_completos
```

## Panel de Administración

Puedes gestionar usuarios y roles desde el panel de administración de Django:

1. Accede a `http://localhost:8001/admin/`
2. Inicia sesión con tu superusuario
3. Encontrarás las secciones "Roles" y "Usuarios"

## Notas Importantes

- El RUT debe ser único y se usa como identificador principal
- Los nombres y apellidos se capitalizan automáticamente al guardar
- El campo `username` está deshabilitado, se usa `usuario_rut` en su lugar
- Para crear un superusuario, se asigna automáticamente el rol "Superadministrador"


# Guía de Migraciones - Conecta DESAM

Esta guía explica cómo ejecutar las migraciones para crear las tablas en MySQL.

## Prerrequisitos

1. ✅ MySQL instalado y corriendo
2. ✅ Base de datos `conecta_desam` creada
3. ✅ Entorno virtual activado
4. ✅ Dependencias instaladas (`pip install -r requirements.txt`)

## Paso 1: Crear la Base de Datos (si aún no existe)

Conéctate a MySQL y ejecuta:

```sql
CREATE DATABASE conecta_desam CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

O desde la línea de comandos:

```bash
mysql -u root -p -e "CREATE DATABASE conecta_desam CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

## Paso 2: Activar el Entorno Virtual

```powershell
# Desde el directorio backend/
.\venv\Scripts\Activate.ps1
```

O en CMD:
```cmd
venv\Scripts\activate.bat
```

## Paso 3: Crear las Migraciones

```bash
python manage.py makemigrations usuarios
```

Esto creará los archivos de migración para los modelos de usuarios y roles.

## Paso 4: Aplicar las Migraciones

```bash
python manage.py migrate
```

Esto creará todas las tablas en MySQL:
- Tablas del sistema de Django (auth, admin, sessions, etc.)
- Tablas de usuarios (usuarios_rol, usuarios_usuario)

## Paso 5: Crear Roles Iniciales (Opcional)

```bash
python manage.py crear_roles_iniciales
```

Esto creará los roles:
- Usuario Estándar
- Administrador
- Superadministrador

## Paso 6: Crear Superusuario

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

## Script Automático (Windows)

También puedes usar el script automático:

```powershell
.\ejecutar-migraciones.ps1
```

Este script:
1. Activa el entorno virtual automáticamente
2. Crea las migraciones
3. Aplica las migraciones
4. Opcionalmente crea los roles iniciales

## Verificar las Tablas Creadas

Para verificar que las tablas se crearon correctamente:

```bash
python manage.py dbshell
```

Luego en MySQL:
```sql
SHOW TABLES;
USE conecta_desam;
SHOW TABLES;
SELECT * FROM usuarios_rol;
```

## Solución de Problemas

### Error: "Can't connect to MySQL server"

- Verifica que MySQL esté corriendo
- Verifica las credenciales en `settings.py`
- Verifica que el host y puerto sean correctos

### Error: "Unknown database 'conecta_desam'"

- Crea la base de datos primero (ver Paso 1)

### Error: "Access denied for user"

- Verifica el usuario y contraseña en `settings.py`
- Verifica que el usuario tenga permisos en la base de datos:
  ```sql
  GRANT ALL PRIVILEGES ON conecta_desam.* TO 'root'@'localhost';
  FLUSH PRIVILEGES;
  ```

### Error: "ModuleNotFoundError: No module named 'django'"

- Activa el entorno virtual
- Instala las dependencias: `pip install -r requirements.txt`

## Comandos Útiles

```bash
# Ver estado de las migraciones
python manage.py showmigrations

# Ver migraciones pendientes
python manage.py showmigrations --plan

# Deshacer última migración (cuidado)
python manage.py migrate usuarios <número_migración_anterior>

# Crear migraciones para todas las apps
python manage.py makemigrations

# Aplicar migraciones específicas
python manage.py migrate usuarios
```


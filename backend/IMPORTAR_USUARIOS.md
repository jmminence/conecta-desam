# Guía de Importación de Usuarios desde Portal Certificaciones

Esta guía explica cómo importar usuarios y roles desde la base de datos de Portal Certificaciones a Conecta DESAM.

## Prerrequisitos

1. ✅ Ambas bases de datos deben estar en el mismo servidor MySQL
2. ✅ Debes tener acceso a ambas bases de datos con las mismas credenciales
3. ✅ Las migraciones de Conecta DESAM deben estar aplicadas
4. ✅ Entorno virtual activado

## Configuración

### Paso 1: Verificar Nombres de Bases de Datos

Por defecto, el script busca la base de datos llamada `portal_certificaciones`. Si tu base de datos tiene otro nombre, deberás especificarlo.

### Paso 2: Verificar Credenciales de MySQL

El script usa las mismas credenciales que están configuradas en `settings.py` de Conecta DESAM. Si las bases de datos están en diferentes servidores o con diferentes credenciales, deberás especificarlas.

## Uso Básico

### Importar Solo Roles

```bash
python manage.py importar_usuarios_portal --solo-roles
```

### Importar Roles y Usuarios

```bash
python manage.py importar_usuarios_portal
```

### Modo Dry-Run (Simulación)

Para ver qué se importaría sin guardar cambios:

```bash
python manage.py importar_usuarios_portal --dry-run
```

## Opciones Avanzadas

### Especificar Base de Datos del Portal

Si tu base de datos tiene otro nombre:

```bash
python manage.py importar_usuarios_portal --db-portal nombre_de_tu_bd
```

### Especificar Credenciales Diferentes

```bash
python manage.py importar_usuarios_portal \
  --db-host localhost \
  --db-user root \
  --db-password tu_password
```

### Combinar Opciones

```bash
python manage.py importar_usuarios_portal \
  --db-portal capacitaciones \
  --db-host 192.168.1.100 \
  --db-user admin \
  --db-password password123 \
  --dry-run
```

## Qué se Importa

### Roles

- Se importan todos los roles de `capacitaciones_rol`
- Si un rol ya existe (por nombre), se omite la creación
- Se mantiene un mapeo de IDs antiguos a nuevos

### Usuarios

Se importan todos los campos:
- ✅ `usuario_rut` (primary key)
- ✅ `primer_nombre`
- ✅ `segundo_nombre`
- ✅ `apellido_paterno`
- ✅ `apellido_materno`
- ✅ `email`
- ✅ `rol` (mapeado al nuevo sistema)
- ✅ `password` (contraseña encriptada, se mantiene)
- ✅ `is_active`
- ✅ `is_staff`
- ✅ `is_superuser`
- ✅ `date_joined`
- ✅ `last_login`

**No se importa:**
- ❌ `centro` (no existe en Conecta DESAM)
- ❌ `foto_perfil` (archivos no se migran automáticamente)

## Comportamiento

### Si el Usuario Ya Existe

Si un usuario con el mismo RUT ya existe en Conecta DESAM:
- Se **actualizan** todos los campos del usuario existente
- Se actualiza el rol si es diferente
- Se mantiene la contraseña del portal (si existe)

### Si el Rol No Existe

Si un usuario tiene un rol que no se pudo mapear:
- El usuario se **omite** y se registra un error
- Se muestra en el resumen final

## Ejemplo Completo

```bash
# 1. Activar entorno virtual
.\venv\Scripts\Activate.ps1

# 2. Verificar qué se importaría (dry-run)
python manage.py importar_usuarios_portal --dry-run

# 3. Importar solo roles primero
python manage.py importar_usuarios_portal --solo-roles

# 4. Importar usuarios
python manage.py importar_usuarios_portal

# 5. Verificar importación
python manage.py shell
>>> from usuarios.models import Usuario, Rol
>>> Rol.objects.count()
>>> Usuario.objects.count()
```

## Solución de Problemas

### Error: "Can't connect to MySQL server"

- Verifica que MySQL esté corriendo
- Verifica las credenciales en los parámetros
- Verifica que ambas bases de datos estén en el mismo servidor

### Error: "Unknown database 'portal_certificaciones'"

- Verifica el nombre de tu base de datos
- Usa `--db-portal` para especificar el nombre correcto

### Error: "Access denied for user"

- Verifica las credenciales de MySQL
- Verifica que el usuario tenga permisos en ambas bases de datos

### Usuarios Omitidos

Si hay usuarios omitidos:
1. Revisa los errores en el resumen
2. Verifica que todos los roles estén mapeados correctamente
3. Verifica que no haya problemas de integridad de datos

### Contraseñas No Funcionan

Las contraseñas se importan encriptadas. Si un usuario no puede hacer login:
- Es posible que necesites resetear la contraseña
- O verificar que el algoritmo de hash sea compatible

## Notas Importantes

⚠️ **Backup**: Siempre haz un backup de ambas bases de datos antes de importar

⚠️ **Duplicados**: El script actualiza usuarios existentes en lugar de crear duplicados

⚠️ **Contraseñas**: Las contraseñas se mantienen encriptadas, los usuarios deberían poder hacer login normalmente

⚠️ **Rol Superadmin**: Si en Portal Certificaciones usan "Superadmin" y en Conecta DESAM usan "Superadministrador", el script creará ambos roles. Considera normalizar los nombres después.

## Verificación Post-Importación

```python
# En el shell de Django
python manage.py shell

from usuarios.models import Usuario, Rol

# Ver roles importados
Rol.objects.all()

# Ver cantidad de usuarios
Usuario.objects.count()

# Ver usuarios por rol
from django.db.models import Count
Usuario.objects.values('rol__nombre').annotate(count=Count('usuario_rut'))

# Verificar un usuario específico
usuario = Usuario.objects.get(usuario_rut='12345678-9')
print(usuario.get_full_name())
print(usuario.rol.nombre)
```


# Conecta DESAM

Proyecto full-stack con Django (backend) y React (frontend).

## Estructura del Proyecto

```
conecta-desam/
├── backend/          # Aplicación Django
│   ├── conecta_desam/
│   ├── usuarios/    # Aplicación de usuarios y roles
│   └── manage.py
├── frontend/         # Aplicación React
│   ├── public/
│   └── src/
└── README.md
```

## Configuración del Backend (Django)

1. Navegar al directorio backend:
```bash
cd backend
```

2. Crear un entorno virtual (recomendado):
```bash
python -m venv venv
```

3. Activar el entorno virtual:
   - Windows PowerShell: `.\venv\Scripts\Activate.ps1`
   - Windows CMD: `venv\Scripts\activate.bat`
   - Linux/Mac: `source venv/bin/activate`

4. Instalar dependencias:
```bash
pip install -r requirements.txt
```

**Nota**: Si usas MySQL, necesitarás instalar las dependencias del sistema primero:
- **Windows**: Descarga MySQL Connector/C desde el sitio oficial de MySQL
- **Linux**: `sudo apt-get install python3-dev default-libmysqlclient-dev build-essential`
- **Mac**: `brew install mysql-client`

5. Configurar Base de Datos MySQL:

Crea un archivo `.env` en el directorio `backend/` con la siguiente configuración:

```bash
# Configuración de Django
SECRET_KEY=tu-secret-key-aqui-cambiar-en-produccion
DEBUG=True

# Configuración de Base de Datos MySQL
DB_ENGINE=mysql
DB_NAME=conecta_desam
DB_USER=root
DB_PASSWORD=tu_password_mysql
DB_HOST=localhost
DB_PORT=3306
```

**Importante**: Antes de configurar Django, asegúrate de crear la base de datos en MySQL:

```sql
CREATE DATABASE conecta_desam CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Si prefieres usar SQLite para desarrollo (por defecto), no necesitas configurar las variables de MySQL.

6. Ejecutar migraciones (cuando se configuren modelos):
```bash
python manage.py migrate
```

7. Crear superusuario (cuando se configuren modelos):
```bash
python manage.py createsuperuser
```

8. Iniciar el servidor de desarrollo:
```bash
python manage.py runserver 8001
```

El backend estará disponible en `http://localhost:8001`

## Configuración del Frontend (React)

1. Navegar al directorio frontend:
```bash
cd frontend
```

2. Instalar dependencias:
```bash
npm install
```

3. Iniciar el servidor de desarrollo:
```bash
npm start
```

El frontend estará disponible en `http://localhost:3000`

## Verificación de la Conexión

Una vez que ambos servidores estén corriendo:

1. **Backend**: Abre `http://localhost:8001` en tu navegador
   - Deberías ver un JSON con información de la API

2. **Frontend**: Abre `http://localhost:3000` en tu navegador
   - Deberías ver la página de bienvenida
   - Si la conexión funciona, verás un mensaje de "✅ Conexión exitosa con el backend"

3. **Admin Panel**: Abre `http://localhost:8001/admin/`
   - Primero necesitas ejecutar las migraciones y crear un superusuario (ver sección siguiente)

## Sistema de Usuarios y Roles

El proyecto incluye un sistema de usuarios y roles similar al de Portal Certificaciones:

- **Modelo de Usuario Personalizado**: Usa RUT como identificador principal
- **Sistema de Roles**: Usuario Estándar, Administrador, Superadministrador
- **API REST**: Endpoints para gestionar usuarios y roles
- **Autenticación**: Sistema de login integrado

### Configuración del Sistema de Usuarios

1. **Aplicar Migraciones**:
```bash
cd backend
python manage.py makemigrations usuarios
python manage.py migrate
```

2. **Crear Roles Iniciales**:
```bash
python manage.py crear_roles_iniciales
```

3. **Crear Superusuario**:
```bash
python manage.py createsuperuser
```

Se te pedirá el RUT (formato: 12345678-9), nombres, apellidos, email y contraseña.

Para más información sobre el sistema de usuarios, consulta `backend/usuarios/README.md`

### Importar Usuarios desde Portal Certificaciones

Si quieres importar usuarios y roles desde Portal Certificaciones:

```bash
cd backend
python manage.py importar_usuarios_portal
```

**Opciones disponibles:**
- `--db-portal NOMBRE`: Especifica el nombre de la base de datos del portal (default: portal_certificaciones)
- `--dry-run`: Simula la importación sin guardar datos
- `--solo-roles`: Importa solo los roles, no los usuarios

**Ejemplo completo:**
```bash
# Ver qué se importaría (simulación)
python manage.py importar_usuarios_portal --dry-run

# Importar solo roles primero
python manage.py importar_usuarios_portal --solo-roles

# Importar usuarios y roles
python manage.py importar_usuarios_portal
```

Para más detalles, consulta `backend/IMPORTAR_USUARIOS.md`

## Próximos Pasos

### 1. Aplicar Migraciones del Sistema

Las migraciones básicas de Django son necesarias para que el sistema funcione correctamente:

```bash
cd backend
python manage.py migrate
```

### 3. Crear Aplicaciones Django

Para agregar funcionalidad al proyecto, crea nuevas aplicaciones:

```bash
cd backend
python manage.py startapp nombre_app
```

Luego agrega `'nombre_app'` a `INSTALLED_APPS` en `settings.py`

### 4. Crear Modelos y APIs

- Define tus modelos en `models.py`
- Crea serializadores con Django REST Framework
- Configura las URLs y vistas para la API
- Crea componentes React para consumir la API

## Base de Datos

El proyecto está configurado para usar **MySQL** por defecto. También puedes usar SQLite para desarrollo.

### Configuración de MySQL

1. **Crear la base de datos en MySQL:**
```sql
CREATE DATABASE conecta_desam CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. **Configurar variables de entorno en `.env`:**
```bash
DB_ENGINE=mysql
DB_NAME=conecta_desam
DB_USER=root
DB_PASSWORD=tu_password
DB_HOST=localhost
DB_PORT=3306
```

Para más detalles, consulta `backend/CONFIGURACION_MYSQL.md`

### Usar SQLite (Alternativa)

Si prefieres SQLite para desarrollo, simplemente no configures las variables de MySQL o establece:
```bash
DB_ENGINE=sqlite
```

## Notas

- El backend está configurado para permitir CORS desde `http://localhost:3000`
- El frontend está configurado con un proxy hacia `http://localhost:8001`
- El backend usa el puerto 8001 por defecto (puedes cambiarlo ejecutando `python manage.py runserver <puerto>`)
- MySQL requiere `mysqlclient` instalado. Ver `backend/CONFIGURACION_MYSQL.md` para detalles


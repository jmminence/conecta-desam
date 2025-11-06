# Configuración de MySQL para Conecta DESAM

Esta guía explica cómo configurar MySQL como base de datos para el proyecto Conecta DESAM.

## Requisitos Previos

1. **MySQL instalado y corriendo**
2. **Python 3.8+**
3. **Dependencias del sistema para mysqlclient**

### Instalación de Dependencias del Sistema

#### Windows
1. Descarga MySQL Connector/C desde: https://dev.mysql.com/downloads/connector/c/
2. O instala MySQL Server completo desde: https://dev.mysql.com/downloads/mysql/

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3-dev default-libmysqlclient-dev build-essential
```

#### Mac
```bash
brew install mysql-client
```

## Configuración Paso a Paso

### 1. Crear la Base de Datos

Conéctate a MySQL y crea la base de datos:

```sql
CREATE DATABASE conecta_desam CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

O desde la línea de comandos:
```bash
mysql -u root -p -e "CREATE DATABASE conecta_desam CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

### 2. Configurar Variables de Entorno

Crea un archivo `.env` en el directorio `backend/` con el siguiente contenido:

```bash
# Configuración de Django
SECRET_KEY=tu-secret-key-seguro-aqui-cambiar-en-produccion
DEBUG=True

# Configuración de Base de Datos MySQL
DB_ENGINE=mysql
DB_NAME=conecta_desam
DB_USER=root
DB_PASSWORD=tu_password_mysql
DB_HOST=localhost
DB_PORT=3306
```

**Reemplaza los valores:**
- `tu-secret-key-seguro-aqui-cambiar-en-produccion`: Genera una clave secreta segura
- `tu_password_mysql`: Tu contraseña de MySQL
- `DB_USER`: Usuario de MySQL (por defecto: root)
- `DB_HOST`: Host de MySQL (por defecto: localhost)
- `DB_PORT`: Puerto de MySQL (por defecto: 3306)

### 3. Instalar Dependencias de Python

```bash
cd backend
pip install -r requirements.txt
```

Esto instalará `mysqlclient` que es necesario para conectar Django con MySQL.

### 4. Verificar la Conexión

Ejecuta las migraciones para verificar que la conexión funciona:

```bash
python manage.py migrate
```

Si todo está correcto, verás las tablas creadas en MySQL.

### 5. Crear Roles Iniciales

```bash
python manage.py crear_roles_iniciales
```

### 6. Crear Superusuario

```bash
python manage.py createsuperuser
```

## Configuración Alternativa: SQLite

Si prefieres usar SQLite para desarrollo (más simple, no requiere instalación adicional):

1. **No crees el archivo .env** o configura:
```bash
DB_ENGINE=sqlite
```

2. Django usará SQLite automáticamente.

## Solución de Problemas

### Error: "mysql_config not found"

**Linux/Mac:**
```bash
sudo apt-get install libmysqlclient-dev  # Ubuntu/Debian
brew install mysql-client                # Mac
```

### Error: "ModuleNotFoundError: No module named 'MySQLdb'"

Verifica que mysqlclient esté instalado:
```bash
pip install mysqlclient
```

### Error de Conexión

Verifica:
1. MySQL está corriendo: `mysql -u root -p`
2. La base de datos existe: `SHOW DATABASES;`
3. Las credenciales en `.env` son correctas
4. El usuario tiene permisos: `GRANT ALL PRIVILEGES ON conecta_desam.* TO 'root'@'localhost';`

### Error de Charset

Si encuentras problemas con caracteres especiales, verifica que la base de datos use utf8mb4:

```sql
ALTER DATABASE conecta_desam CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## Verificar la Configuración

Para verificar que todo está funcionando:

```bash
python manage.py dbshell
```

Esto abrirá la consola de MySQL y podrás ejecutar comandos SQL directamente.

## Cambiar Entre SQLite y MySQL

Simplemente cambia la variable `DB_ENGINE` en tu archivo `.env`:
- `DB_ENGINE=mysql` → Usa MySQL
- `DB_ENGINE=sqlite` → Usa SQLite (por defecto si no existe .env)

## Producción

Para producción, asegúrate de:
1. Usar un archivo `.env` diferente con `DEBUG=False`
2. Configurar una contraseña segura para MySQL
3. Usar un usuario de MySQL específico (no root)
4. Configurar conexiones SSL si es necesario
5. Configurar timeouts apropiados según tu infraestructura


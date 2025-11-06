# Instalación de MySQL para Django en Windows

## Problema Común

En Windows, `mysqlclient` puede ser difícil de instalar porque requiere:
- Compiladores de C/C++
- Librerías de MySQL
- Configuración adicional

## Solución: Usar PyMySQL

PyMySQL es una alternativa pura en Python que no requiere compiladores y es mucho más fácil de instalar en Windows.

## Instalación

### Paso 1: Instalar PyMySQL

```bash
pip install PyMySQL
```

O desde requirements.txt:
```bash
pip install -r requirements.txt
```

### Paso 2: Verificar la Instalación

El proyecto ya está configurado para usar PyMySQL automáticamente. El archivo `settings.py` incluye:

```python
import pymysql
pymysql.install_as_MySQLdb()
```

Esto hace que PyMySQL funcione como si fuera mysqlclient.

## Alternativa: Instalar mysqlclient (Más Complejo)

Si prefieres usar `mysqlclient` en Windows:

### Opción A: Usar ruedas precompiladas (Recomendado)

```bash
pip install mysqlclient
```

Si falla, descarga una rueda precompilada desde:
https://www.lfd.uci.edu/~gohlke/pythonlibs/#mysqlclient

Luego instala:
```bash
pip install mysqlclient-2.1.1-cp313-cp313-win_amd64.whl
```

### Opción B: Instalar desde fuente (Requiere Visual Studio)

1. Instalar Visual Studio Build Tools
2. Instalar MySQL Connector/C
3. Instalar mysqlclient:
```bash
pip install mysqlclient
```

## Verificar la Instalación

Para verificar que todo funciona:

```python
python manage.py check --database default
```

O simplemente intenta crear las migraciones:

```bash
python manage.py makemigrations
```

## Ventajas de PyMySQL

✅ **Fácil instalación**: No requiere compiladores
✅ **Puro Python**: Funciona en cualquier plataforma
✅ **Compatible**: Funciona igual que mysqlclient
✅ **Rápido**: Rendimiento similar para la mayoría de casos

## Desventajas

⚠️ **Ligeramente más lento**: En algunos casos específicos puede ser un poco más lento que mysqlclient, pero la diferencia es mínima para la mayoría de aplicaciones.

## Nota

Si cambias de PyMySQL a mysqlclient en el futuro, solo necesitas:
1. Remover `import pymysql` y `pymysql.install_as_MySQLdb()` de settings.py
2. Cambiar `PyMySQL` por `mysqlclient` en requirements.txt
3. Reinstalar: `pip install mysqlclient`


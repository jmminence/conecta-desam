# Script para configurar MySQL en Conecta DESAM
# Este script ayuda a configurar las variables de entorno para MySQL

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Configuración de MySQL - Conecta DESAM" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar si existe el archivo .env
$envFile = ".env"
if (Test-Path $envFile) {
    Write-Host "⚠ El archivo .env ya existe." -ForegroundColor Yellow
    $sobrescribir = Read-Host "¿Deseas sobrescribirlo? (s/N)"
    if ($sobrescribir -ne "s" -and $sobrescribir -ne "S") {
        Write-Host "Operación cancelada." -ForegroundColor Red
        exit
    }
}

Write-Host "Por favor, proporciona la siguiente información:" -ForegroundColor Yellow
Write-Host ""

# Obtener configuración
$secretKey = Read-Host "Secret Key (deja vacío para generar uno aleatorio)"
if ([string]::IsNullOrWhiteSpace($secretKey)) {
    $secretKey = -join ((48..57) + (65..90) + (97..122) | Get-Random -Count 50 | ForEach-Object {[char]$_})
    Write-Host "✓ Secret Key generado automáticamente" -ForegroundColor Green
}

$debug = Read-Host "DEBUG (True/False) [True]"
if ([string]::IsNullOrWhiteSpace($debug)) {
    $debug = "True"
}

Write-Host ""
Write-Host "--- Configuración de MySQL ---" -ForegroundColor Cyan
$dbEngine = Read-Host "¿Usar MySQL? (s/N)"
if ($dbEngine -eq "s" -or $dbEngine -eq "S") {
    $dbEngine = "mysql"
    $dbName = Read-Host "Nombre de la base de datos [conecta_desam]"
    if ([string]::IsNullOrWhiteSpace($dbName)) {
        $dbName = "conecta_desam"
    }
    
    $dbUser = Read-Host "Usuario de MySQL [root]"
    if ([string]::IsNullOrWhiteSpace($dbUser)) {
        $dbUser = "root"
    }
    
    $dbPassword = Read-Host "Contraseña de MySQL" -AsSecureString
    $dbPasswordPlain = [Runtime.InteropServices.Marshal]::PtrToStringAuto(
        [Runtime.InteropServices.Marshal]::SecureStringToBSTR($dbPassword)
    )
    
    $dbHost = Read-Host "Host de MySQL [localhost]"
    if ([string]::IsNullOrWhiteSpace($dbHost)) {
        $dbHost = "localhost"
    }
    
    $dbPort = Read-Host "Puerto de MySQL [3306]"
    if ([string]::IsNullOrWhiteSpace($dbPort)) {
        $dbPort = "3306"
    }
} else {
    $dbEngine = "sqlite"
    $dbName = ""
    $dbUser = ""
    $dbPasswordPlain = ""
    $dbHost = ""
    $dbPort = ""
}

# Crear contenido del archivo .env
$envContent = @"
# Configuración de Django
SECRET_KEY=$secretKey
DEBUG=$debug

"@

if ($dbEngine -eq "mysql") {
    $envContent += @"
# Configuración de Base de Datos MySQL
DB_ENGINE=mysql
DB_NAME=$dbName
DB_USER=$dbUser
DB_PASSWORD=$dbPasswordPlain
DB_HOST=$dbHost
DB_PORT=$dbPort
"@
} else {
    $envContent += @"
# Configuración de Base de Datos (SQLite por defecto)
DB_ENGINE=sqlite
"@
}

# Escribir archivo
try {
    $envContent | Out-File -FilePath $envFile -Encoding UTF8 -NoNewline
    Write-Host ""
    Write-Host "✓ Archivo .env creado exitosamente" -ForegroundColor Green
    Write-Host ""
    
    if ($dbEngine -eq "mysql") {
        Write-Host "⚠ IMPORTANTE: Asegúrate de crear la base de datos en MySQL:" -ForegroundColor Yellow
        Write-Host "   CREATE DATABASE $dbName CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "Luego ejecuta las migraciones:" -ForegroundColor Yellow
        Write-Host "   python manage.py migrate" -ForegroundColor Cyan
    } else {
        Write-Host "Se usará SQLite por defecto." -ForegroundColor Green
        Write-Host "Para ejecutar las migraciones:" -ForegroundColor Yellow
        Write-Host "   python manage.py migrate" -ForegroundColor Cyan
    }
} catch {
    Write-Host "✗ Error al crear el archivo .env: $_" -ForegroundColor Red
    exit 1
}


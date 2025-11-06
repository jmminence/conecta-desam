# Script para ejecutar migraciones en Conecta DESAM
# Este script crea y aplica las migraciones

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Ejecutando Migraciones - Conecta DESAM" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar si estamos en el directorio correcto
if (-not (Test-Path "manage.py")) {
    Write-Host "✗ Error: No se encuentra manage.py" -ForegroundColor Red
    Write-Host "   Asegúrate de ejecutar este script desde el directorio backend/" -ForegroundColor Yellow
    exit 1
}

# Verificar si existe el entorno virtual
$venvPath = "venv"
if (Test-Path $venvPath) {
    Write-Host "✓ Activando entorno virtual..." -ForegroundColor Green
    & "$venvPath\Scripts\Activate.ps1"
} else {
    Write-Host "⚠ No se encontró entorno virtual en venv/" -ForegroundColor Yellow
    Write-Host "   Continuando sin entorno virtual..." -ForegroundColor Yellow
    Write-Host ""
}

# Crear migraciones
Write-Host "Creando migraciones para usuarios..." -ForegroundColor Cyan
python manage.py makemigrations usuarios

if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ Error al crear migraciones" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "✓ Migraciones creadas exitosamente" -ForegroundColor Green
Write-Host ""

# Aplicar migraciones
Write-Host "Aplicando migraciones..." -ForegroundColor Cyan
python manage.py migrate

if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ Error al aplicar migraciones" -ForegroundColor Red
    Write-Host ""
    Write-Host "Verifica:" -ForegroundColor Yellow
    Write-Host "  1. Que MySQL esté corriendo" -ForegroundColor Yellow
    Write-Host "  2. Que la base de datos 'conecta_desam' exista" -ForegroundColor Yellow
    Write-Host "  3. Que las credenciales en settings.py sean correctas" -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "✓ Migraciones aplicadas exitosamente" -ForegroundColor Green
Write-Host ""

# Crear roles iniciales
Write-Host "¿Deseas crear los roles iniciales? (s/N)" -ForegroundColor Yellow
$crearRoles = Read-Host
if ($crearRoles -eq "s" -or $crearRoles -eq "S") {
    Write-Host ""
    Write-Host "Creando roles iniciales..." -ForegroundColor Cyan
    python manage.py crear_roles_iniciales
    Write-Host ""
    Write-Host "✓ Roles iniciales creados" -ForegroundColor Green
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "¡Proceso completado!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan


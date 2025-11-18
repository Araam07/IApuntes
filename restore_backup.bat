@echo off
chcp 65001 > nul
title Restaurar Copia de Seguridad
echo ========================================
echo    RESTAURAR COPIA DE SEGURIDAD
echo ========================================
echo.

set "BACKUP_DIR=..\backups"

if not exist "%BACKUP_DIR%" (
    echo ❌ No hay directorio de backups
    pause
    exit /b 1
)

echo 📂 Copias de seguridad disponibles:
echo.
dir "%BACKUP_DIR%" /B /AD | findstr "backup_"
echo.

set /p BACKUP_NAME="Escribe el nombre de la carpeta a restaurar: "
set "RESTORE_PATH=%BACKUP_DIR%\%BACKUP_NAME%"

if not exist "%RESTORE_PATH%" (
    echo ❌ La copia de seguridad no existe: %RESTORE_PATH%
    pause
    exit /b 1
)

echo.
echo ⚠️  ¡ATENCIÓN!
echo    Se restaurará la versión: %BACKUP_NAME%
echo    Esto SOBREESCRIBIRÁ los archivos actuales
echo.
set /p CONFIRMAR="¿Continuar? (s/n): "
if /i not "%CONFIRMAR%"=="s" (
    echo ❌ Operación cancelada
    pause
    exit /b 0
)

echo.
echo 🔄 Restaurando copia de seguridad...
xcopy /E /I /Y "%RESTORE_PATH%\*" "." >nul

if errorlevel 1 (
    echo ❌ Error restaurando la copia
) else (
    echo ✅ Copia restaurada exitosamente: %BACKUP_NAME%
    echo 💡 Ahora puedes hacer commit de esta versión si lo deseas
)

pause
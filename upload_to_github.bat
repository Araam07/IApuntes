@echo off
chcp 65001 > nul
title Backup y Subida a GitHub
echo ========================================
echo    BACKUP Y SUBIDA SEGURA A GITHUB
echo ========================================
echo.

REM Verificar si estamos en un repositorio git
git status >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: No es un repositorio git
    echo Ejecuta primero: git init
    pause
    exit /b 1
)

echo ✅ Repositorio git encontrado
echo.

REM === COPIA DE SEGURIDAD LOCAL ===
echo 🔄 Creando copia de seguridad local...
set "BACKUP_DIR=..\backups"
set "TIMESTAMP=%date:~-4%-%date:~-7,2%-%date:~-10,2%_%time:~0,2%-%time:~3,2%"
set "TIMESTAMP=%TIMESTAMP: =0%"
set "BACKUP_PATH=%BACKUP_DIR%\backup_%TIMESTAMP%"

if not exist "%BACKUP_DIR%" mkdir "%BACKUP_DIR%"
xcopy /E /I /Y "." "%BACKUP_PATH%\" >nul

if errorlevel 1 (
    echo ⚠️  No se pudo crear copia de seguridad local
) else (
    echo ✅ Copia de seguridad creada: %BACKUP_PATH%
)

REM === VER CAMBIOS ANTES DE SUBIR ===
echo.
echo 📋 Cambios detectados:
git status --short

REM === PREGUNTAR DESCRIPCIÓN DEL COMMIT ===
echo.
set /p COMMIT_MSG="📝 Describe los cambios de esta versión: "
if "%COMMIT_MSG%"=="" (
    set "COMMIT_MSG=Actualización automática - %date% %time%"
)

REM === CONFIRMAR ANTES DE CONTINUAR ===
echo.
echo ⚠️  ¿Continuar con la subida?
echo    - Se crearán: commit '%COMMIT_MSG%'
echo    - Se subirán todos los cambios a GitHub
echo.
set /p CONFIRMAR="¿Continuar? (s/n): "
if /i not "%CONFIRMAR%"=="s" (
    echo ❌ Operación cancelada por el usuario
    pause
    exit /b 0
)

REM === PROCESO GIT ===
echo.
echo 📦 Añadiendo archivos al repositorio...
git add .

echo 💾 Creando commit...
git commit -m "%COMMIT_MSG%"

REM Verificar si hay remote configurado
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo.
    echo 🌐 Configurando repositorio remoto...
    set /p GITHUB_URL="Pega la URL de tu repositorio GitHub: "
    git remote add origin %GITHUB_URL%
    git branch -M main
)

REM Subir a GitHub
echo.
echo 🚀 Subiendo a GitHub...
git push -u origin main

if errorlevel 1 (
    echo.
    echo ❌ ERROR: No se pudo subir a GitHub
    echo.
    echo 🔧 Posibles soluciones:
    echo 1. Verifica tu conexión a internet
    echo 2. Ejecuta: git push -u origin main --force (SOLO si es necesario)
    echo 3. Revisa conflictos con: git status
    echo.
    echo 💾 Tu copia de seguridad local está en: %BACKUP_PATH%
) else (
    echo.
    echo ✅ ¡Éxito! Proyecto actualizado en GitHub
    echo 📅 Commit: %COMMIT_MSG%
    echo 💾 Backup local: %BACKUP_PATH%
    echo 🌐 Repositorio: https://github.com/tu-usuario/Generador-Apuntes-IA
    echo.
    echo 💡 Consejo: Los cambios anteriores siguen disponibles en el historial de Git
)

pause
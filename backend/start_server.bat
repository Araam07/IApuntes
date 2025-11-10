@echo off
chcp 65001 > nul
title Generador de Apuntes IA - Servidor
echo ========================================
echo    GENERADOR DE APUNTES IA - SERVIDOR
echo ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python no está instalado o no está en el PATH
    echo Instala Python desde: https://python.org
    pause
    exit /b 1
)

REM Verificar si requirements.txt existe
if not exist "requirements.txt" (
    echo ❌ ERROR: requirements.txt no encontrado
    echo Asegúrate de ejecutar este script desde la carpeta backend
    pause
    exit /b 1
)

REM Verificar si .env existe
if not exist ".env" (
    echo ⚠️  ADVERTENCIA: Archivo .env no encontrado
    echo Creando archivo .env de ejemplo...
    copy .env.example .env >nul 2>&1
    echo ✅ Archivo .env creado. Configura tus API keys.
)

REM Navegar a la carpeta app
cd /d "%~dp0"

echo 🔧 Iniciando servidor FastAPI...
echo 📍 URL: http://localhost:8000
echo 📚 Docs: http://localhost:8000/docs
echo 🛑 Presiona Ctrl+C para detener el servidor
echo.

REM Ejecutar el servidor
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

if errorlevel 1 (
    echo.
    echo ❌ ERROR: No se pudo iniciar el servidor
    echo Posibles soluciones:
    echo 1. Ejecuta install_deps.bat para instalar dependencias
    echo 2. Verifica que todos los archivos .py estén en app/
    echo 3. Revisa que no haya errores en el código Python
    pause
)
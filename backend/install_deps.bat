@echo off
chcp 65001 > nul
title Instalando Dependencias
echo ========================================
echo    INSTALANDO DEPENDENCIAS PYTHON
echo ========================================
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python no encontrado
    echo Instala Python 3.8+ desde: https://python.org
    pause
    exit /b 1
)

echo ✅ Python encontrado
python --version

REM Verificar pip
pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: pip no está disponible
    echo Reinstala Python e incluye pip
    pause
    exit /b 1
)

echo ✅ pip encontrado

REM Instalar dependencias
echo.
echo 📦 Instalando dependencias desde requirements.txt...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ❌ ERROR: Falló la instalación de dependencias
    echo Intentando instalar manualmente...
    pip install fastapi uvicorn openai requests python-dotenv
)

echo.
echo ✅ Dependencias instaladas correctamente
echo 🚀 Ahora puedes ejecutar start_server.bat
pause
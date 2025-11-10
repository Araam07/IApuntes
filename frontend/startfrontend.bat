@echo off
chcp 65001 > nul
title Generador de Apuntes IA - Frontend
echo ========================================
echo    GENERADOR DE APUNTES IA - FRONTEND
echo ========================================
echo.

REM Verificar que el archivo index.html existe
if not exist "index.html" (
    echo ❌ ERROR: index.html no encontrado
    echo Asegúrate de ejecutar desde la carpeta frontend
    pause
    exit /b 1
)

echo ✅ Iniciando interfaz web...
echo 📍 Abriendo: %cd%\index.html
echo 🌐 El frontend se abrirá en tu navegador predeterminado
echo.

REM Abrir en el navegador
start "" "index.html"

echo ✅ Frontend iniciado
echo 💡 Asegúrate de que el backend esté ejecutándose en http://localhost:8000
pause
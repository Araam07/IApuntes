@echo off
chcp 65001 > nul
title 🌐 Frontend - Generador IA
echo ========================================
echo    GENERADOR DE APUNTES IA - FRONTEND  
echo ========================================
echo.
echo 🚀 Iniciando servidor web...
echo 📍 URLs disponibles:
echo    💻 http://localhost:3000
echo    📱 http://[TU-IP]:3000
echo.
echo 🔧 Asegúrate de que el backend esté en: http://localhost:8000
echo.

REM Abrir navegador automáticamente
start http://localhost:3000

REM Iniciar servidor
python -m http.server 3000 --bind 0.0.0.0
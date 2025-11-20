@echo off
chcp 65001 > nul
title 🔄 Actualizador de IP
echo ========================================
echo    ACTUALIZADOR AUTOMÁTICO DE IP
echo ========================================
echo.

echo 🎯 Detectando IP y configurando frontend...
python actualizar_ip.py

if %errorlevel% neq 0 (
    echo.
    echo ❌ Error al actualizar la IP
    echo 💡 Asegúrate de que Python esté instalado
    pause
    exit /b 1
)

echo.
echo ✅ IP configurada correctamente
echo 📱 Las URLs están listas arriba
pause
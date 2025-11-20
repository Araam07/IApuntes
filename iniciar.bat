@echo off
chcp 65001 > nul
title 🚀 Generador de Apuntes IA
echo ========================================
echo    GENERADOR DE APUNTES IA
echo ========================================
echo.

echo 🎯 Paso 1/3: Actualizando IP automáticamente...
call actualizar_solo_ip.bat

if %errorlevel% neq 0 (
    echo ❌ Error en la configuración
    pause
    exit /b 1
)

echo.
echo 🔥 Paso 2/3: Iniciando servidores...
echo.

echo 📡 Abriendo Backend...
start "🚀 Backend - Generador IA" cmd /k "cd /d %~dp0backend && echo [BACKEND] Iniciando servidor... && echo [BACKEND] Espera hasta ver 'Uvicorn running on http://0.0.0.0:8000' && echo [BACKEND] && start_server.bat"

echo ⏳ Esperando que el backend inicie...
timeout /t 3 /nobreak >nul

echo 🌐 Abriendo Frontend...
start "🌐 Frontend - Generador IA" cmd /k "cd /d %~dp0frontend && echo [FRONTEND] Iniciando servidor... && echo [FRONTEND] Espera hasta ver 'Serving HTTP on 0.0.0.0 port 3000' && echo [FRONTEND] && start_frontend.bat"

echo.
echo ✅ Paso 3/3: ¡Todo listo!
echo.
echo 📱 ACCESO DESDE MÓVIL:
echo    Usa la URL que empieza con http://[TU-IP]:3000
echo.
echo 💻 ACCESO DESDE ORDENADOR:
echo    http://localhost:3000
echo.
echo 🔧 BACKEND API:
echo    http://localhost:8000
echo    http://localhost:8000/docs
echo.
echo 💡 INSTRUCCIONES:
echo    1. Espera a que ambos servidores terminen de cargar
echo    2. Ve a las URLs en tu navegador
echo    3. ¡Disfruta de tu generador de apuntes!
echo.
echo 🛑 Para cerrar: Presiona Ctrl+C en cada terminal
echo.
pause
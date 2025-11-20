import socket
from pathlib import Path
import re

def get_ip():
    """Obtiene la IP local automáticamente"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(('8.8.8.8', 80))
            return s.getsockname()[0]
    except:
        return 'localhost'

def main():
    print("🎯 ACTUALIZADOR AUTOMÁTICO DE IP")
    print("=" * 40)
    
    ip = get_ip()
    print(f'📡 IP detectada: {ip}')

    # Actualizar app.js
    frontend_path = Path(__file__).parent / 'frontend'
    app_js_path = frontend_path / 'app.js'

    try:
        with open(app_js_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Buscar y reemplazar la línea de API_BASE_URL
        new_content = re.sub(
            r"const API_BASE_URL = 'http://[^']+';",
            f"const API_BASE_URL = 'http://{ip}:8000';",
            content
        )

        with open(app_js_path, 'w', encoding='utf-8') as f:
            f.write(new_content)

        print(f'✅ Frontend actualizado con IP: {ip}')
        print(f'📱 URL para móvil: http://{ip}:3000')
        print(f'💻 URL para ordenador: http://localhost:3000')
        
    except Exception as e:
        print(f'❌ Error actualizando frontend: {e}')

if __name__ == "__main__":
    main()
# REEMPLAZAR completamente el contenido de exportador.py con esto:

import os
import json
import re
from datetime import datetime
from typing import Dict, Any

class ExportadorApuntes:
    def __init__(self):
        self.historial_file = "historial_apuntes.json"
    
    def _cargar_apunte(self, id_apunte: int) -> Dict[str, Any]:
        """Carga un apunte específico del historial"""
        try:
            with open(self.historial_file, 'r', encoding='utf-8') as f:
                historial = json.load(f)
            
            for apunte in historial:
                if apunte.get("id") == id_apunte:
                    return apunte
            raise ValueError(f"Apunte con ID {id_apunte} no encontrado")
        except Exception as e:
            raise Exception(f"Error cargando apunte: {str(e)}")
    
    def exportar_txt(self, apunte: Dict[str, Any], incluir_metadata: bool = True) -> str:
        """Exporta a formato TXT simple"""
        contenido = []
        
        if incluir_metadata:
            contenido.extend([
                f"APUNTES GENERADOS - {apunte['tema']}",
                "=" * 50,
                f"Materia: {apunte.get('materia', 'General')}",
                f"Fecha: {apunte.get('fecha', '')}",
                f"Tiempo generación: {apunte.get('tiempo_generacion', 0)}s",
                "=" * 50,
                ""
            ])
        
        # Limpiar markdown básico para TXT
        texto_limpio = self._limpiar_markdown_para_txt(apunte['apuntes'])
        contenido.append(texto_limpio)
        contenido.append("\n" + "=" * 50)
        contenido.append("Generado con Generador de Apuntes IA")
        
        return "\n".join(contenido)
    
    def exportar_html(self, apunte: Dict[str, Any], incluir_metadata: bool = True) -> str:
        """Exporta a HTML con formato profesional"""
        html_content = []
        
        html_content.append("""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Apuntes: """ + apunte['tema'] + """</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.7;
            color: #1f2937;
            background: #f9fafb;
            padding: 0;
            margin: 0;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            min-height: 100vh;
        }
        .header {
            background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%);
            color: white;
            padding: 40px 30px;
            text-align: center;
        }
        .header h1 {
            font-size: 2.2rem;
            margin-bottom: 10px;
            font-weight: 700;
        }
        .metadata {
            background: #f8fafc;
            padding: 25px 30px;
            border-bottom: 1px solid #e5e7eb;
        }
        .metadata-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            max-width: 600px;
            margin: 0 auto;
        }
        .meta-item {
            text-align: center;
            padding: 12px;
            background: white;
            border-radius: 8px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }
        .meta-label {
            font-size: 0.85rem;
            color: #6b7280;
            margin-bottom: 4px;
            font-weight: 600;
        }
        .meta-value {
            font-size: 1rem;
            color: #1f2937;
            font-weight: 500;
        }
        .content {
            padding: 40px 30px;
        }
        .apuntes-content {
            max-width: 800px;
            margin: 0 auto;
        }
        /* Estilos para Markdown convertido */
        .apuntes-content h1 {
            color: #1f2937;
            font-size: 1.8rem;
            margin: 2rem 0 1rem 0;
            padding-bottom: 0.5rem;
            border-bottom: 3px solid #2563eb;
            font-weight: 700;
        }
        .apuntes-content h2 {
            color: #374151;
            font-size: 1.5rem;
            margin: 1.8rem 0 0.8rem 0;
            padding-bottom: 0.3rem;
            border-bottom: 2px solid #e5e7eb;
            font-weight: 600;
        }
        .apuntes-content h3 {
            color: #4b5563;
            font-size: 1.3rem;
            margin: 1.5rem 0 0.5rem 0;
            font-weight: 600;
        }
        .apuntes-content h4, .apuntes-content h5, .apuntes-content h6 {
            color: #6b7280;
            margin: 1.2rem 0 0.5rem 0;
            font-weight: 600;
        }
        .apuntes-content p {
            margin: 1rem 0;
            color: #4b5563;
        }
        .apuntes-content ul, .apuntes-content ol {
            margin: 1rem 0 1rem 2rem;
        }
        .apuntes-content li {
            margin: 0.5rem 0;
            color: #4b5563;
        }
        .apuntes-content code {
            background: #f3f4f6;
            padding: 0.2rem 0.4rem;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            color: #dc2626;
        }
        .apuntes-content pre {
            background: #1f2937;
            color: #f9fafb;
            padding: 1.5rem;
            border-radius: 8px;
            overflow-x: auto;
            margin: 1.5rem 0;
            font-family: 'Courier New', monospace;
            font-size: 0.9rem;
            line-height: 1.5;
        }
        .apuntes-content pre code {
            background: none;
            color: inherit;
            padding: 0;
        }
        .apuntes-content blockquote {
            border-left: 4px solid #2563eb;
            padding: 1rem 1.5rem;
            margin: 1.5rem 0;
            background: #f0f9ff;
            color: #1e40af;
            font-style: italic;
        }
        .apuntes-content table {
            width: 100%;
            border-collapse: collapse;
            margin: 1.5rem 0;
            background: white;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }
        .apuntes-content th, .apuntes-content td {
            border: 1px solid #e5e7eb;
            padding: 0.75rem 1rem;
            text-align: left;
        }
        .apuntes-content th {
            background: #f8fafc;
            font-weight: 600;
            color: #374151;
        }
        .apuntes-content strong {
            color: #1f2937;
            font-weight: 600;
        }
        .apuntes-content em {
            color: #6b7280;
            font-style: italic;
        }
        .footer {
            text-align: center;
            padding: 30px;
            background: #f8fafc;
            color: #6b7280;
            border-top: 1px solid #e5e7eb;
            margin-top: 40px;
        }
        @media (max-width: 768px) {
            .container { margin: 0; }
            .header { padding: 30px 20px; }
            .header h1 { font-size: 1.8rem; }
            .content { padding: 30px 20px; }
            .metadata { padding: 20px; }
            .metadata-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📚 """ + apunte['tema'] + """</h1>
            <p>Apuntes generados automáticamente</p>
        </div>
""")
        
        if incluir_metadata:
            fecha = apunte.get('fecha', '')
            if fecha:
                try:
                    fecha_obj = datetime.fromisoformat(fecha.replace('Z', '+00:00'))
                    fecha_formateada = fecha_obj.strftime("%d/%m/%Y a las %H:%M")
                except:
                    fecha_formateada = fecha
            
            html_content.append("""
        <div class="metadata">
            <div class="metadata-grid">
                <div class="meta-item">
                    <div class="meta-label">Materia</div>
                    <div class="meta-value">""" + apunte.get('materia', 'General') + """</div>
                </div>
                <div class="meta-item">
                    <div class="meta-label">Fecha de generación</div>
                    <div class="meta-value">""" + fecha_formateada + """</div>
                </div>
                <div class="meta-item">
                    <div class="meta-label">Tiempo de generación</div>
                    <div class="meta-value">""" + str(apunte.get('tiempo_generacion', 0)) + """ segundos</div>
                </div>
            </div>
        </div>
""")
        
        html_content.append("""
        <div class="content">
            <div class="apuntes-content">
""")
        
        # Convertir Markdown a HTML profesional
        html_content.append(self._markdown_a_html_avanzado(apunte['apuntes']))
        
        html_content.append("""
            </div>
        </div>
        <div class="footer">
            <p>Generado con <strong>Generador de Apuntes IA</strong> - Herramienta educativa inteligente</p>
        </div>
    </div>
</body>
</html>
""")
        
        return "\n".join(html_content)
    
    def _limpiar_markdown_para_txt(self, markdown: str) -> str:
        """Limpia markdown para formato TXT manteniendo estructura"""
        texto = markdown
        
        # Eliminar emojis y caracteres especiales
        texto = re.sub(r'[^\w\s\n\-*#=:.,;!?()@]', '', texto)
        
        # Reemplazar headers
        texto = re.sub(r'^#+\s+(.+)$', r'\1\n' + '='*50, texto, flags=re.MULTILINE)
        texto = re.sub(r'^##+\s+(.+)$', r'\1\n' + '-'*30, texto, flags=re.MULTILINE)
        
        # Limpiar formato básico
        texto = texto.replace('**', '').replace('__', '').replace('*', '').replace('_', '')
        
        # Mantener listas
        texto = re.sub(r'^\s*[\-\*\+]\s+', '• ', texto, flags=re.MULTILINE)
        
        # Limpiar código
        texto = re.sub(r'```[\w]*\n', '', texto)
        texto = texto.replace('```', '')
        
        return texto
    
    def _markdown_a_html_avanzado(self, markdown: str) -> str:
        """Conversión avanzada de Markdown a HTML"""
        html = markdown
        
        # Headers (### Header -> <h3>Header</h3>)
        html = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
        html = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
        html = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
        html = re.sub(r'^#### (.+)$', r'<h4>\1</h4>', html, flags=re.MULTILINE)
        html = re.sub(r'^##### (.+)$', r'<h5>\1</h5>', html, flags=re.MULTILINE)
        html = re.sub(r'^###### (.+)$', r'<h6>\1</h6>', html, flags=re.MULTILINE)
        
        # Negritas e itálicas
        html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html)
        html = re.sub(r'__(.*?)__', r'<strong>\1</strong>', html)
        html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', html)
        html = re.sub(r'_(.*?)_', r'<em>\1</em>', html)
        
        # Listas no ordenadas
        html = re.sub(r'^\s*[\-\*\+]\s+(.+)$', r'<li>\1</li>', html, flags=re.MULTILINE)
        html = re.sub(r'(<li>.*</li>\n)+', r'<ul>\g<0></ul>', html)
        
        # Listas ordenadas
        html = re.sub(r'^\s*\d+\.\s+(.+)$', r'<li>\1</li>', html, flags=re.MULTILINE)
        html = re.sub(r'(<li>.*</li>\n)+', r'<ol>\g<0></ol>', html)
        
        # Código en línea
        html = re.sub(r'`([^`]+)`', r'<code>\1</code>', html)
        
        # Bloques de código
        html = re.sub(r'```(\w+)?\n(.*?)\n```', r'<pre><code class="\1">\2</code></pre>', html, flags=re.DOTALL)
        
        # Citas
        html = re.sub(r'^>\s+(.+)$', r'<blockquote>\1</blockquote>', html, flags=re.MULTILINE)
        
        # Líneas horizontales
        html = html.replace('---', '<hr>')
        html = html.replace('***', '<hr>')
        
        # Párrafos (convertir líneas consecutivas en párrafos)
        lines = html.split('\n')
        html_lines = []
        current_paragraph = []
        
        for line in lines:
            if line.strip() == '':
                if current_paragraph:
                    html_lines.append('<p>' + ' '.join(current_paragraph) + '</p>')
                    current_paragraph = []
                html_lines.append('')
            elif line.startswith(('<h', '<ul', '<ol', '<li', '<pre', '<blockquote', '<hr')):
                if current_paragraph:
                    html_lines.append('<p>' + ' '.join(current_paragraph) + '</p>')
                    current_paragraph = []
                html_lines.append(line)
            else:
                current_paragraph.append(line.strip())
        
        if current_paragraph:
            html_lines.append('<p>' + ' '.join(current_paragraph) + '</p>')
        
        html = '\n'.join(html_lines)
        
        # Tablas básicas (mejora futura)
        html = re.sub(r'\|(.+)\|', r'<tr><td>\1</td></tr>', html)
        html = re.sub(r'<tr><td>(.+?)</td></tr>\n<tr><td>[-|: ]+</td></tr>', 
                     r'<table><thead><tr><th>\1</th></tr></thead><tbody>', html)
        
        return html

exportador = ExportadorApuntes()
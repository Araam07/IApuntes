def construir_prompt_avanzado(tema: str, contexto: str, materia: str, nivel: str) -> str:
    """Construye prompts estructurados para diferentes materias"""
    
    plantillas = {
        "Matemáticas": """
Como profesor de matemáticas para ingeniería, crea apuntes EXCEPCIONALES sobre: {tema}

CONTEXTO: {contexto}
NIVEL: {nivel}

ESTRUCTURA:
1. 🎯 CONCEPTO CENTRAL (Explicación intuitiva)
2. 📐 FORMULACIÓN MATEMÁTICA (Fórmulas clave)
3. 🔢 2 EJEMPLOS RESUELTOS PASO A PASO
4. ⚡ APLICACIÓN EN INGENIERÍA
5. ⚠️ ERRORES COMUNES
6. 💡 CONSEJOS DE ESTUDIO

FORMATO: Markdown, claro y conciso.
""",
        
        "Programación": """
Como ingeniero de software senior, enseña: {tema}

CONTEXTO: {contexto}
NIVEL: {nivel}

ESTRUCTURA:
1. 🎯 ¿QUÉ ES? (Definición simple)
2. 🛠️ SINTAXIS Y USO (Código en Python/C++)
3. 📝 2 EJEMPLOS PRÁCTICOS
4. 🔧 APLICACIÓN EN PROYECTOS REALES
5. ✅ BUENAS PRÁCTICAS
6. ❌ PÉSIMAS PRÁCTICAS
7. 🚀 EJERCICIO PROPUESTO

ENFÓCATE EN: Claridad y aplicación práctica.
""",
        
        "Circuitos": """
Como ingeniero electrónico experimentado, explica: {tema}

CONTEXTO: {contexto}
NIVEL: {nivel}

ESTRUCTURA:
1. 🎯 FUNDAMENTOS FÍSICOS
2. 🔌 DIAGRAMA Y COMPONENTES
3. 📊 ANÁLISIS MATEMÁTICO
4. 🔧 3 CASOS PRÁCTICOS
5. ⚡ APLICACIONES INDUSTRIALES
6. 🔍 TÉCNICAS DE MEDICIÓN

INCLUYE: Analogías para conceptos abstractos.
"""
    }
    
    estructura_base = plantillas.get(materia, """
Crea apuntes académicos excelentes sobre: {tema}

CONTEXTO: {contexto}
NIVEL: {nivel}

ESTRUCTURA:
1. 📖 INTRODUCCIÓN
2. 🎯 CONCEPTOS CLAVE
3. 📝 EXPLICACIÓN DETALLADA
4. 🔢 EJEMPLOS PRÁCTICOS
5. 💡 APLICACIONES
6. 📚 RECURSOS ADICIONALES

OBJETIVO: Que un estudiante pueda entender y aplicar el tema.
""")
    
    return estructura_base.format(tema=tema, contexto=contexto, nivel=nivel)
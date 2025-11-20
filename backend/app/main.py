from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import time
import uvicorn
import json
import os
from datetime import datetime
import sys
from pathlib import Path

current_dir = Path(__file__).parent
project_root = current_dir.parent.parent  # Esto va a IApuntes/
frontend_path = project_root / 'frontend'

print(f"🔍 Ruta del frontend: {frontend_path}")
print(f"✅ Existe frontend: {frontend_path.exists()}")

# Importar módulos desde el mismo directorio
from .models import SolicitudApuntes, RespuestaApuntes, SolicitudExportacion, RespuestaExportacion
from .exportador import exportador
from .prompt_builder import construir_prompt_avanzado
from .ia_handler import manejador_ia

HISTORIAL_FILE = "historial_apuntes.json"

app = FastAPI(
    title="Generador de Apuntes IA",
    description="API para generar apuntes académicos usando IA",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory=frontend_path), name="static")

if frontend_path.exists():
    app.mount("/static", StaticFiles(directory=str(frontend_path)), name="static")
    print("✅ Frontend montado correctamente")
else:
    print(f"❌ NO SE ENCONTRÓ: {frontend_path}")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    index_path = frontend_path / 'index.html'
    if index_path.exists():
        return FileResponse(str(index_path))
    else:
        return {"error": "Frontend no encontrado", "path": str(index_path)}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": time.time()}

@app.get("/historial")
async def obtener_historial():
    """Obtener todos los apuntes generados"""
    try:
        if os.path.exists(HISTORIAL_FILE):
            with open(HISTORIAL_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/historial/{id_apunte}")
async def eliminar_apunte(id_apunte: int):
    """Eliminar un apunte específico del historial"""
    try:
        if not os.path.exists(HISTORIAL_FILE):
            raise HTTPException(status_code=404, detail="No hay historial disponible")
        
        with open(HISTORIAL_FILE, 'r', encoding='utf-8') as f:
            historial = json.load(f)
        
        # Buscar y eliminar el apunte
        apunte_index = None
        for i, apunte in enumerate(historial):
            if apunte.get("id") == id_apunte:
                apunte_index = i
                break
        
        if apunte_index is None:
            raise HTTPException(status_code=404, detail="Apunte no encontrado")
        
        # Eliminar el apunte
        historial.pop(apunte_index)
        
        # Guardar el historial actualizado
        with open(HISTORIAL_FILE, 'w', encoding='utf-8') as f:
            json.dump(historial, f, ensure_ascii=False, indent=2)
        
        return {"mensaje": f"Apunte {id_apunte} eliminado correctamente"}
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al eliminar apunte: {str(e)}")

@app.post("/generar-apuntes", response_model=RespuestaApuntes)
async def generar_apuntes(solicitud: SolicitudApuntes):
    try:
        start_time = time.time()
        
        if not solicitud.tema.strip():
            raise HTTPException(status_code=400, detail="El tema no puede estar vacío")
        
        prompt = construir_prompt_avanzado(
            tema=solicitud.tema,
            contexto=solicitud.contexto,
            materia=solicitud.materia,
            nivel=solicitud.nivel_dificultad
        )
        
        print(f"📝 Generando apuntes: {solicitud.tema}")
        apuntes = manejador_ia.generar_respuesta(prompt)
        tiempo_procesamiento = round(time.time() - start_time, 2)
        
        print(f"✅ Apuntes generados en {tiempo_procesamiento}s")
        
        # GUARDAR EN HISTORIAL
        entrada_historial = {
            "id": int(datetime.now().timestamp()),
            "fecha": datetime.now().isoformat(),
            "tema": solicitud.tema,
            "materia": solicitud.materia,
            "apuntes": apuntes,
            "tiempo_generacion": tiempo_procesamiento
        }
        historial = []
        if os.path.exists(HISTORIAL_FILE):
            with open(HISTORIAL_FILE, 'r', encoding='utf-8') as f:
                historial = json.load(f)
        
        historial.append(entrada_historial)
        
        with open(HISTORIAL_FILE, 'w', encoding='utf-8') as f:
            json.dump(historial, f, ensure_ascii=False, indent=2)
        
        return RespuestaApuntes(
            apuntes=apuntes,
            tema=solicitud.tema,
            materia=solicitud.materia,
            tiempo_procesamiento=tiempo_procesamiento
        )
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@app.post("/exportar-apuntes")
async def exportar_apuntes(solicitud: SolicitudExportacion):
    try:
        apunte = exportador._cargar_apunte(solicitud.id_apunte)
        
        if solicitud.formato == "txt":
            contenido = exportador.exportar_txt(apunte, solicitud.incluir_metadata)
            nombre_archivo = f"apuntes_{apunte['tema'].replace(' ', '_')}.txt"
            
        elif solicitud.formato == "html":
            contenido = exportador.exportar_html(apunte, solicitud.incluir_metadata)
            nombre_archivo = f"apuntes_{apunte['tema'].replace(' ', '_')}.html"
            
        elif solicitud.formato == "pdf":
            # Por ahora devolvemos error hasta implementar PDF
            raise HTTPException(status_code=400, detail="Exportación PDF en desarrollo")
        else:
            raise HTTPException(status_code=400, detail="Formato no soportado")
        
        return {
            "contenido": contenido,
            "formato": solicitud.formato,
            "nombre_archivo": nombre_archivo,
            "tamaño": len(contenido.encode('utf-8'))
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/apuntes/{id_apunte}")
async def obtener_apunte_por_id(id_apunte: int):
    """Obtener un apunte específico por ID"""
    try:
        with open(HISTORIAL_FILE, 'r', encoding='utf-8') as f:
            historial = json.load(f)
        
        for apunte in historial:
            if apunte.get("id") == id_apunte:
                return apunte
        
        raise HTTPException(status_code=404, detail="Apunte no encontrado")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Solo ejecutar si se llama directamente
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
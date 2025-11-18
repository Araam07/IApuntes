from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import time
import uvicorn
import json
import os
from datetime import datetime

# Importar módulos desde el mismo directorio
from .models import SolicitudApuntes, RespuestaApuntes
from .prompt_builder import construir_prompt_avanzado
from .ia_handler import manejador_ia

HISTORIAL_FILE = "historial_apuntes.json"

app = FastAPI(
    title="Generador de Apuntes IA",
    description="API para generar apuntes académicos usando IA",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "mensaje": "🚀 Generador de Apuntes IA activo", 
        "version": "1.0.0",
        "endpoints": {
            "generar_apuntes": "POST /generar-apuntes",
            "health_check": "GET /health"
        }
    }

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

# Solo ejecutar si se llama directamente
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
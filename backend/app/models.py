from pydantic import BaseModel
from typing import Optional

# Modelos para las solicitudes y respuestas
class SolicitudApuntes(BaseModel):
    tema: str
    contexto: Optional[str] = ""
    materia: str = "General"
    nivel_dificultad: str = "Universidad"

class RespuestaApuntes(BaseModel):
    apuntes: str
    tema: str
    materia: str
    tiempo_procesamiento: float

class SolicitudExportacion(BaseModel):
    id_apunte: int
    formato: str  # "txt", "pdf", "html"
    incluir_metadata: bool = True

class RespuestaExportacion(BaseModel):
    contenido: str
    formato: str
    nombre_archivo: str
    tamaño: int
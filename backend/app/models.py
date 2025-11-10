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
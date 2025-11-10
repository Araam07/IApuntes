import os
import requests
import openai
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

class ManejadorIA:
    def __init__(self):
        self.configurar_apis()
    
    def configurar_apis(self):
        """Configura las claves API desde variables de entorno"""
        self.groq_key = os.getenv("GROQ_API_KEY")
        self.openrouter_key = os.getenv("OPENROUTER_API_KEY")
        self.deepseek_key = os.getenv("DEEPSEEK_API_KEY")
        self.openai_key = os.getenv("OPENAI_API_KEY")
        
        print("🔧 Configurando APIs...")
        print(f"   - Groq: {'✅' if self.groq_key else '❌'}")
        print(f"   - OpenRouter: {'✅' if self.openrouter_key else '❌'}")
        print(f"   - DeepSeek: {'✅' if self.deepseek_key else '❌'}")
        print(f"   - OpenAI: {'✅' if self.openai_key else '❌'}")

    def generar_con_groq(self, prompt: str) -> Optional[str]:
        """Usa Groq Cloud - principal (más rápido y confiable)"""
        if not self.groq_key:
            return None
            
        try:
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.groq_key}"},
                json={
                    "messages": [
                        {
                            "role": "system", 
                            "content": "Eres un tutor experto en ingeniería. Crea apuntes estructurados, claros y educativos."
                        },
                        {"role": "user", "content": prompt}
                    ],
                    "model": "llama-3.1-8b-instant",
                    "temperature": 0.7,
                    "max_tokens": 2000
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            else:
                print(f"❌ Error Groq: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Error con Groq: {e}")
            return None

    def generar_con_openrouter(self, prompt: str) -> Optional[str]:
        """Usa OpenRouter - alternativa gratuita"""
        if not self.openrouter_key:
            return None

        try:
            response = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.openrouter_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "google/gemma-2b-it:free",
                    "messages": [
                        {
                            "role": "system",
                            "content": "Eres un tutor experto en ingeniería. Crea apuntes estructurados y educativos."
                        },
                        {"role": "user", "content": prompt}
                    ],
                    "max_tokens": 1500
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            else:
                print(f"❌ Error OpenRouter: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Error con OpenRouter: {e}")
            return None

    def generar_con_deepseek(self, prompt: str) -> Optional[str]:
        """Usa DeepSeek - requiere saldo"""
        if not self.deepseek_key:
            return None

        try:
            response = requests.post(
                "https://api.deepseek.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.deepseek_key}"},
                json={
                    "model": "deepseek-chat",
                    "messages": [
                        {"role": "system", "content": "Eres un tutor experto en ingeniería."},
                        {"role": "user", "content": prompt}
                    ],
                    "max_tokens": 2000,
                    "temperature": 0.7
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            else:
                print(f"❌ Error DeepSeek: {response.status_code}")
                return None
        except Exception as e:
            print(f"❌ Error con DeepSeek: {e}")
            return None

    def generar_con_openai(self, prompt: str) -> Optional[str]:
        """Usa OpenAI - opcional"""
        if not self.openai_key:
            return None
            
        try:
            client = openai.OpenAI(api_key=self.openai_key)
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Eres un tutor experto en ingeniería."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1500,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"❌ Error con OpenAI: {e}")
            return None

    def generar_respuesta(self, prompt: str) -> str:
        """Orquestador principal - intenta proveedores en orden de prioridad"""
        print(f"🎯 Generando respuesta ({len(prompt)} caracteres)")
        
        proveedores = [
            ("Groq", self.generar_con_groq),
            ("OpenRouter", self.generar_con_openrouter),
            ("DeepSeek", self.generar_con_deepseek),
            ("OpenAI", self.generar_con_openai),
        ]
        
        for nombre, proveedor in proveedores:
            print(f"🔄 Probando {nombre}...")
            respuesta = proveedor(prompt)
            if respuesta:
                print(f"✅ Éxito con {nombre}")
                return respuesta
        
        print("⚠️ Usando fallback mejorado")
        return self.generar_respuesta_fallback(prompt)

    def generar_respuesta_fallback(self, prompt: str) -> str:
        """Fallback con contenido útil cuando las APIs fallan"""
        tema = "el tema solicitado"
        if "sobre:" in prompt:
            for line in prompt.split('\n'):
                if "sobre:" in line:
                    tema = line.split("sobre:")[1].strip()
                    break
        
        return f"""# 📚 Apuntes sobre: {tema}

## 🎯 Información Importante

Los servicios de IA están siendo configurados para proporcionar apuntes detallados.

**Mientras tanto, te recomiendo:**

### 📖 Recursos Inmediatos:
1. **Libro de texto** - Capítulo sobre "{tema}"
2. **Apuntes de clase** - Tus notas son el mejor recurso  
3. **Video tutoriales** - Canales educativos en YouTube
4. **Ejercicios prácticos** - La práctica consolida el aprendizaje

### 🔍 Búsquedas Específicas:
- "{tema} definición"
- "{tema} ejemplos prácticos"
- "{tema} aplicaciones en ingeniería"

*El servicio de IA estará completamente operativo pronto.*
"""

manejador_ia = ManejadorIA()
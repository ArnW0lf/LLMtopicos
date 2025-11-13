import google.generativeai as genai
from django.conf import settings
import json

# Configura la API de Gemini con la clave de settings.py
try:
    genai.configure(api_key=settings.GEMINI_API_KEY)
except Exception as e:
    print(f"Error configurando la API de Gemini: {e}")

# Este es el prompt (instrucción) que le daremos a Gemini.
# Está basado EXACTAMENTE en el JSON de salida que tu proyecto requiere.
def crear_prompt(titulo, contenido):
    return f"""
    Eres un experto en marketing de redes sociales. Tu tarea es adaptar el siguiente contenido para 5 plataformas.

    Contenido Original:
    Título: "{titulo}"
    Contenido: "{contenido}"

    Debes retornar ÚNICAMENTE un objeto JSON válido, sin ningún texto antes o después. La estructura debe ser la siguiente:

    {{
      "facebook": {{
        "text": "Texto adaptado para Facebook (tono casual/informativo, ~240 caracteres).",
        "hashtags": ["#Innovacion", "#Tecnologia"],
        "character_count": 0 
      }},
      "instagram": {{
        "text": "Texto adaptado para Instagram (tono visual/casual, ~180 caracteres).",
        "hashtags": ["#Tech", "#Innovation", "#NewFeature"],
        "character_count": 0,
        "suggested_image_prompt": "Prompt para IA de imagen (ej. 'Modern tech interface')"
      }},
      "linkedin": {{
        "text": "Texto adaptado para LinkedIn (tono profesional, ~400 caracteres).",
        "hashtags": ["#Technology", "#Innovation"],
        "character_count": 0,
        "tone": "professional"
      }},
      "tiktok": {{
        "text": "Texto adaptado para TikTok (tono joven/trending, ~150 caracteres).",
        "hashtags": ["#Tech", "#Viral", "#NewFeature"],
        "character_count": 0,
        "video_hook": "Primera frase llamativa para el video (max 10 palabras)."
      }},
      "whatsapp": {{
        "text": "Texto adaptado para WhatsApp (tono conversacional/directo, ~300 caracteres, usa emojis).",
        "character_count": 0,
        "format": "conversational"
      }}
    }}

    Instrucciones Adicionales:
    - Reemplaza los textos de ejemplo con el contenido real adaptado.
    - Calcula el 'character_count' real para cada texto.
    - NO incluyas '```json' ni '```' en la respuesta. Solo el JSON.
    """

def adaptar_contenido_con_gemini(titulo, contenido):
    if not settings.GEMINI_API_KEY:
        return {"error": "API Key de Gemini no configurada."}

    try:
        # Modelo recomendado: flash es rápido y económico/gratuito
        model = genai.GenerativeModel('models/gemini-flash-latest')

        prompt = crear_prompt(titulo, contenido)

        # Configuraciones para forzar salida JSON (en modelos más nuevos)
        generation_config = genai.types.GenerationConfig(
            response_mime_type="application/json"
        )

        response = model.generate_content(prompt, generation_config=generation_config)

        # Limpiar y convertir la respuesta de texto a un diccionario de Python
        respuesta_json = json.loads(response.text)

        return respuesta_json

    except Exception as e:
        print(f"Error al llamar a la API de Gemini: {e}")
        return {"error": f"Error al procesar la solicitud: {e}"}
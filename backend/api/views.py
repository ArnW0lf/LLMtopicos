from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .llm_service import adaptar_contenido_con_gemini # Importamos tu función

class AdaptarContenidoView(APIView):
    """
    Endpoint de API para adaptar contenido usando Gemini.
    Recibe:
    {
        "titulo": "...",
        "contenido": "..."
    }
    Retorna:
    {
        "facebook": {...},
        "instagram": {...},
        ...
    }
    """
    def post(self, request, *args, **kwargs):
        titulo = request.data.get('titulo')
        contenido = request.data.get('contenido')

        if not titulo or not contenido:
            return Response(
                {"error": "Se requieren 'titulo' y 'contenido'"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # ¡Llamamos a tu servicio de Gemini!
        try:
            resultado = adaptar_contenido_con_gemini(titulo, contenido)
            
            if "error" in resultado:
                return Response(resultado, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
                
            # ¡Éxito! Retornamos el JSON de Gemini
            return Response(resultado, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": f"Error interno del servidor: {e}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
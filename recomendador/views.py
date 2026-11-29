import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.views import APIView

from .gerador_recomendacao import gerador_recomendacao

logger = logging.getLogger(__name__)


class AnalisarView(APIView):
    authentication_classes = []
    permission_classes = []
    throttle_classes = [AnonRateThrottle]

    def post(self, request):
        texto = str(request.data.get("texto", "")).strip()

        if not texto:
            return Response({"erro": "Envie o campo 'texto'."},
                            status=status.HTTP_400_BAD_REQUEST)
        if len(texto) > 3000:
            return Response({"erro": "Texto muito longo (máx. 3000 caracteres)."},
                            status=status.HTTP_400_BAD_REQUEST)

        try:
            resultado = gerador_recomendacao(texto)
        except Exception:
            logger.exception("Falha ao gerar a recomendação")
            return Response({"erro": "Falha ao analisar. Tente novamente."},
                            status=status.HTTP_502_BAD_GATEWAY)

        return Response(resultado)
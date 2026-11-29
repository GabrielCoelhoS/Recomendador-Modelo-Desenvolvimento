from .gerador_recomendacao import gerador_recomendacao
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(["POST"])
def index(request):

    result = None

    if request.method == "POST":

        question = request.POST.get("question")

    if not question:
        return Response({"detail": "campo 'question' obrigatório"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        result = gerador_recomendacao(question)
        return Response(result)
    except Exception as e:
        return Response({
            "answer": "Erro interno. Pergunta: " + question,
            "error": str(e)
        })

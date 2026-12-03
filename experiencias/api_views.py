from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Experiencia
from .serializers import ExperienciaSerializer


class ListaExperienciasAPI(APIView):
    http_method_names = ['get']

    def get(self, request):
        experiencias = Experiencia.objects.filter(publicada=True)

        categoria = request.GET.get('categoria')

        if categoria:
            experiencias = experiencias.filter(categorias__id=categoria).distinct()

        serializer = ExperienciaSerializer(experiencias, many=True)
        return Response(serializer.data)


class DetalleExperienciaAPI(APIView):
    http_method_names = ['get']

    def get(self, request, id):
        experiencia = get_object_or_404(
            Experiencia,
            id=id,
            publicada=True
        )

        serializer = ExperienciaSerializer(experiencia)
        return Response(serializer.data)
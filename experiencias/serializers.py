from rest_framework import serializers
from .models import Experiencia


class ExperienciaSerializer(serializers.ModelSerializer):
    categorias = serializers.StringRelatedField(many=True)

    class Meta:
        model = Experiencia
        fields = [
            'id',
            'nombre',
            'descripcion',
            'ubicacion',
            'latitud',
            'longitud',
            'imagen',
            'fecha',
            'duracion',
            'precio',
            'capacidad_maxima',
            'cupos_disponibles',
            'categorias'
        ]
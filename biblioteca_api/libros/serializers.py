from rest_framework import serializers
from .models import Libros, Autores

class LibrosSerializer(serializers.ModelSerializer):
    class Meta:
        model = Libros
        fields = '__all__'  # incluye todos los campos del modelo


class AutoresSerializer(serializers.ModelSerializer):
    class Meta:
        model = Autores
        fields = '__all__'  # incluye todos los campos del modelo


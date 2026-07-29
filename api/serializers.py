from rest_framework import serializers
from peliculas.models import Pelicula, Director
from django.core.files.base import ContentFile
import base64


class PeliculaSerializer(serializers.ModelSerializer):
    poster = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    director_nombre = serializers.CharField(source='director.nombre', read_only=True)

    class Meta:
        model = Pelicula
        fields = ['id', 'titulo', 'anio_estreno', 'genero', 'duracion_minutos', 'poster', 'director', 'director_nombre']

    def validate_poster(self, value):
        if value and isinstance(value, str) and value.startswith('data:'):
            try:
                format, imgstr = value.split(';base64,')
                ext = format.split('/')[-1]
                return ContentFile(
                    base64.b64decode(imgstr),
                    name=f'poster.{ext}'
                )
            except Exception:
                raise serializers.ValidationError("La imagen no está en base64 válido.")
        return value


class DirectorSerializer(serializers.ModelSerializer):
    peliculas = PeliculaSerializer(many=True, read_only=True)

    class Meta:
        model = Director
        fields = ['id', 'nombre', 'nacionalidad', 'fecha_nacimiento', 'peliculas']
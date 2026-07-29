from django.db import models


class Director(models.Model):
    nombre = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.nombre


class Pelicula(models.Model):
    titulo = models.CharField(max_length=200)
    anio_estreno = models.IntegerField()
    genero = models.CharField(max_length=100, blank=True)
    duracion_minutos = models.IntegerField(null=True, blank=True)
    poster = models.ImageField(upload_to="peliculas_posters", null=True, blank=True)
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name="peliculas"
    )

    def __str__(self):
        return self.titulo
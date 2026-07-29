from django.contrib import admin
from .models import Pelicula, Director


class PeliculaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "director", "anio_estreno", "genero")


class DirectorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "nacionalidad")


admin.site.register(Pelicula, PeliculaAdmin)
admin.site.register(Director, DirectorAdmin)
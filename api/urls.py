from django.urls import path, include
from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register(r'peliculas', views.PeliculaViewSet)
router.register(r'directores', views.DirectorViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
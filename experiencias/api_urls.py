from django.urls import path
from .api_views import ListaExperienciasAPI, DetalleExperienciaAPI

urlpatterns = [
    path('experiencias/', ListaExperienciasAPI.as_view(), name='api_experiencias'),
    path('experiencias/<int:id>/', DetalleExperienciaAPI.as_view(), name='api_detalle'),
]
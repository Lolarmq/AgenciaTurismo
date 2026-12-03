from django.urls import path
from .migrations import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
]

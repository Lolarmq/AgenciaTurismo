from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    path('catalogo/', views.catalogo, name='catalogo'),

    path('experiencia/<int:id>/', views.detalle_experiencia, name='detalle_experiencia'),

    path('reservar/<int:id>/', views.reservar, name='reservar'),

    path('mis-reservas/', views.mis_reservas, name='mis_reservas'),

    path('cancelar-reserva/<int:id>/', views.cancelar_reserva, name='cancelar_reserva'),

    path('login/', auth_views.LoginView.as_view(
        template_name='experiencias/login.html'
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

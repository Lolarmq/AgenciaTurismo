from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Categoria, Experiencia, Reserva

admin.site.register(Categoria)
admin.site.register(Experiencia)
admin.site.register(Reserva)
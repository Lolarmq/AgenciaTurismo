from django.db import models
from django.contrib.auth.models import User


class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class Experiencia(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    ubicacion = models.CharField(max_length=200)

    latitud = models.DecimalField(max_digits=9, decimal_places=6)
    longitud = models.DecimalField(max_digits=9, decimal_places=6)

    imagen = models.ImageField(
        upload_to='experiencias/',
        blank=True,
        null=True
    )

    fecha = models.DateField()
    duracion = models.PositiveIntegerField()

    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    capacidad_maxima = models.PositiveIntegerField()
    cupos_disponibles = models.PositiveIntegerField(default = 0)

    publicada = models.BooleanField(default=True)

    categorias = models.ManyToManyField(
        Categoria,
        related_name='experiencias'
    )

    def __str__(self):
        return self.nombre


class Reserva(models.Model):

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reservas'
    )

    experiencia = models.ForeignKey(
        Experiencia,
        on_delete=models.CASCADE,
        related_name='reservas'
    )

    fecha_reserva = models.DateTimeField(auto_now_add=True)

    cantidad_personas = models.PositiveIntegerField()

    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('cancelada', 'Cancelada'),
    ]

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='pendiente'
    )

    def __str__(self):
        return f"Reserva de {self.usuario} - {self.experiencia}"
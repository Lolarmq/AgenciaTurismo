from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import transaction
from django.db.models import Q, F, ExpressionWrapper, DecimalField
from .clima import obtener_clima
from .models import Categoria, Experiencia, Reserva


def inicio(request):
    experiencias = Experiencia.objects.filter(
        publicada=True,
        fecha__gte=timezone.localdate()
    ).order_by('fecha')[:6]

    return render(request, 'experiencias/inicio.html', {
        'experiencias': experiencias
    })


def catalogo(request):
    experiencias = Experiencia.objects.filter(publicada=True)
    categorias = Categoria.objects.all()

    buscar = request.GET.get('buscar')

    if buscar:
        experiencias = experiencias.filter(
            Q(nombre__icontains=buscar) |
            Q(descripcion__icontains=buscar)
        )

    categoria = request.GET.get('categoria')

    if categoria:
        experiencias = experiencias.filter(
            categorias__id=categoria
        ).distinct()

    ubicacion = request.GET.get('ubicacion')

    if ubicacion:
        experiencias = experiencias.filter(
            ubicacion__icontains=ubicacion
        )

    fecha = request.GET.get('fecha')

    if fecha:
        experiencias = experiencias.filter(fecha=fecha)

    experiencias = experiencias.order_by('fecha')

    return render(request, 'experiencias/catalogo.html', {
        'experiencias': experiencias,
        'categorias': categorias,
        'buscar': buscar,
        'categoria_seleccionada': categoria,
        'ubicacion': ubicacion,
        'fecha': fecha
    })


def detalle_experiencia(request, id):
    experiencia = get_object_or_404(
        Experiencia,
        id=id,
        publicada=True
    )

    clima = obtener_clima(
        experiencia.latitud,
        experiencia.longitud
    )

    return render(request, 'experiencias/detalle_experiencia.html', {
        'experiencia': experiencia,
        'clima': clima
    })

@login_required
def reservar(request, id):
    if request.method == 'POST':
        cantidad = request.POST.get('cantidad_personas')

        try:
            cantidad = int(cantidad)
        except (TypeError, ValueError):
            messages.error(request, 'Debes ingresar una cantidad válida.')
            return redirect('detalle_experiencia', id=id)

        with transaction.atomic():
            experiencia = get_object_or_404(
                Experiencia.objects.select_for_update(),
                id=id,
                publicada=True
            )

            if experiencia.fecha < timezone.localdate():
                messages.error(request, 'No puedes reservar una experiencia pasada.')

            elif cantidad <= 0:
                messages.error(request, 'La cantidad debe ser mayor a cero.')

            elif cantidad > experiencia.cupos_disponibles:
                messages.error(request, 'No hay suficientes cupos disponibles.')

            else:
                Reserva.objects.create(
                    usuario=request.user,
                    experiencia=experiencia,
                    cantidad_personas=cantidad
                )

                experiencia.cupos_disponibles -= cantidad
                experiencia.save()

                messages.success(request, '¡Tu reserva se realizó correctamente!')

        return redirect('mis_reservas')

    return redirect('detalle_experiencia', id=id)


@login_required
def mis_reservas(request):
    reservas = Reserva.objects.filter(
        usuario=request.user
    ).annotate(
        total=ExpressionWrapper(
            F('experiencia__precio') * F('cantidad_personas'),
            output_field=DecimalField(
                max_digits=12,
                decimal_places=2
            )
        )
    ).order_by('-fecha_reserva')

    return render(request, 'experiencias/mis_reservas.html', {
        'reservas': reservas
    })


@login_required
def cancelar_reserva(request, id):
    if request.method == 'POST':
        with transaction.atomic():
            reserva = get_object_or_404(
                Reserva.objects.select_for_update(),
                id=id,
                usuario=request.user
            )

            if reserva.estado != 'cancelada':
                experiencia = get_object_or_404(
                    Experiencia.objects.select_for_update(),
                    id=reserva.experiencia_id
                )

                experiencia.cupos_disponibles += reserva.cantidad_personas
                experiencia.save()

                reserva.estado = 'cancelada'
                reserva.save()

                messages.success(request, 'Tu reserva fue cancelada correctamente.')

            else:
                messages.info(request, 'Esta reserva ya está cancelada.')

    return redirect('mis_reservas')

# Create your views here.

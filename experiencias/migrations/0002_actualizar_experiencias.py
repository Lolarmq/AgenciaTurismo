
from django.db import migrations, models
import django.db.models.deletion


def conservar_datos(apps, schema_editor):
    Experiencia = apps.get_model('experiencias', 'Experiencia')

    for experiencia in Experiencia.objects.all():
        # Conservar la categoría que tenía anteriormente
        if experiencia.categoria_id:
            experiencia.categorias.add(experiencia.categoria_id)

        # Inicializar los cupos disponibles
        experiencia.cupos_disponibles = experiencia.capacidad_maxima
        experiencia.save(update_fields=['cupos_disponibles'])


class Migration(migrations.Migration):

    dependencies = [
        ('experiencias', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='experiencia',
            old_name='cupos',
            new_name='capacidad_maxima',
        ),

        migrations.AddField(
            model_name='experiencia',
            name='duracion',
            field=models.PositiveIntegerField(default=0),
            preserve_default=False,
        ),

        migrations.AddField(
            model_name='experiencia',
            name='cupos_disponibles',
            field=models.PositiveIntegerField(default=0),
        ),

        migrations.AddField(
            model_name='experiencia',
            name='categorias',
            field=models.ManyToManyField(
                related_name='experiencias',
                to='experiencias.categoria',
            ),
        ),

        migrations.RunPython(conservar_datos),

        migrations.RemoveField(
            model_name='experiencia',
            name='categoria',
        ),
    ]

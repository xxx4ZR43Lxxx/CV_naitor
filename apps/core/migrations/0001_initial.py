from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="DemoTaskRun",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("status", models.CharField(choices=[("pending", "En cola"), ("completed", "Completada"), ("failed", "Fallida")], default="pending", max_length=16)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("finished_at", models.DateTimeField(blank=True, null=True)),
                ("message", models.CharField(blank=True, max_length=240)),
            ],
            options={"verbose_name": "ejecución de tarea de prueba", "verbose_name_plural": "ejecuciones de tarea de prueba", "ordering": ["-created_at"]},
        ),
    ]

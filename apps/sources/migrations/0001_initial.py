from django.db import migrations, models


def create_hacker_news_source(apps, schema_editor):
    source_model = apps.get_model("sources", "Source")
    source_model.objects.using(schema_editor.connection.alias).get_or_create(
        platform="hacker_news",
        identifier="",
        defaults={"name": "Hacker News · empleos", "active": True},
    )


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Source",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("platform", models.CharField(choices=[("greenhouse", "Greenhouse"), ("lever", "Lever"), ("ashby", "Ashby"), ("hacker_news", "Hacker News")], max_length=24)),
                ("identifier", models.CharField(blank=True, help_text="Slug del tablero de empresa. Déjalo vacío para Hacker News.", max_length=120)),
                ("active", models.BooleanField(default=True)),
                ("configuration", models.JSONField(blank=True, default=dict)),
                ("last_run_at", models.DateTimeField(blank=True, null=True)),
                ("last_success_at", models.DateTimeField(blank=True, null=True)),
                ("last_error", models.CharField(blank=True, max_length=500)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"verbose_name": "fuente", "verbose_name_plural": "fuentes", "ordering": ["platform", "name"]},
        ),
        migrations.AddConstraint(
            model_name="source",
            constraint=models.UniqueConstraint(fields=("platform", "identifier"), name="unique_platform_source_identifier"),
        ),
        migrations.RunPython(create_hacker_news_source, migrations.RunPython.noop),
    ]

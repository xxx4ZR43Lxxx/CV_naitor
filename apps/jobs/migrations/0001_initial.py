import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [("sources", "0001_initial")]

    operations = [
        migrations.CreateModel(
            name="Job",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("external_id", models.CharField(max_length=180)),
                ("fingerprint", models.CharField(db_index=True, max_length=64)),
                ("title", models.CharField(max_length=240)),
                ("company", models.CharField(blank=True, max_length=180)),
                ("location", models.CharField(blank=True, max_length=240)),
                ("workplace_type", models.CharField(blank=True, max_length=40)),
                ("salary_min", models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True)),
                ("salary_max", models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True)),
                ("salary_currency", models.CharField(blank=True, max_length=8)),
                ("published_at", models.DateTimeField(blank=True, null=True)),
                ("job_url", models.URLField(blank=True, max_length=1000)),
                ("apply_url", models.URLField(blank=True, max_length=1000)),
                ("description", models.TextField(blank=True)),
                ("raw_data", models.JSONField(blank=True, default=dict)),
                ("first_seen_at", models.DateTimeField(auto_now_add=True)),
                ("last_seen_at", models.DateTimeField(auto_now=True)),
                ("duplicate_of", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="duplicates", to="jobs.job")),
                ("source", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="jobs", to="sources.source")),
            ],
            options={"verbose_name": "vacante", "verbose_name_plural": "vacantes", "ordering": ["-published_at", "-first_seen_at"]},
        ),
        migrations.AddConstraint(
            model_name="job",
            constraint=models.UniqueConstraint(fields=("source", "external_id"), name="unique_source_job_id"),
        ),
        migrations.AddIndex(
            model_name="job",
            index=models.Index(fields=["-published_at", "source"], name="job_date_source_idx"),
        ),
    ]

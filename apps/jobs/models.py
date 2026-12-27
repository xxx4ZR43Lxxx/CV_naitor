from django.db import models

from apps.sources.models import Source


class Job(models.Model):
    source = models.ForeignKey(Source, on_delete=models.PROTECT, related_name="jobs")
    external_id = models.CharField(max_length=180)
    fingerprint = models.CharField(max_length=64, db_index=True)
    duplicate_of = models.ForeignKey(
        "self", on_delete=models.SET_NULL, blank=True, null=True, related_name="duplicates"
    )
    title = models.CharField(max_length=240)
    company = models.CharField(max_length=180, blank=True)
    location = models.CharField(max_length=240, blank=True)
    workplace_type = models.CharField(max_length=40, blank=True)
    salary_min = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    salary_max = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    salary_currency = models.CharField(max_length=8, blank=True)
    published_at = models.DateTimeField(blank=True, null=True)
    job_url = models.URLField(max_length=1000, blank=True)
    apply_url = models.URLField(max_length=1000, blank=True)
    description = models.TextField(blank=True)
    raw_data = models.JSONField(default=dict, blank=True)
    first_seen_at = models.DateTimeField(auto_now_add=True)
    last_seen_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_at", "-first_seen_at"]
        constraints = [
            models.UniqueConstraint(fields=["source", "external_id"], name="unique_source_job_id")
        ]
        indexes = [models.Index(fields=["-published_at", "source"], name="job_date_source_idx")]
        verbose_name = "vacante"
        verbose_name_plural = "vacantes"

    def __str__(self) -> str:
        return f"{self.title} · {self.company}"

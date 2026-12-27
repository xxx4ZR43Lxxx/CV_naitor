from django.db import models


class Source(models.Model):
    class Platform(models.TextChoices):
        GREENHOUSE = "greenhouse", "Greenhouse"
        LEVER = "lever", "Lever"
        ASHBY = "ashby", "Ashby"
        HACKER_NEWS = "hacker_news", "Hacker News"

    name = models.CharField(max_length=120)
    platform = models.CharField(max_length=24, choices=Platform.choices)
    identifier = models.CharField(
        max_length=120,
        blank=True,
        help_text="Slug del tablero de empresa. Déjalo vacío para Hacker News.",
    )
    active = models.BooleanField(default=True)
    configuration = models.JSONField(default=dict, blank=True)
    last_run_at = models.DateTimeField(blank=True, null=True)
    last_success_at = models.DateTimeField(blank=True, null=True)
    last_error = models.CharField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["platform", "name"]
        constraints = [
            models.UniqueConstraint(
                fields=["platform", "identifier"],
                name="unique_platform_source_identifier",
            )
        ]
        verbose_name = "fuente"
        verbose_name_plural = "fuentes"

    def __str__(self) -> str:
        return f"{self.name} ({self.get_platform_display()})"

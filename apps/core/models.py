from django.db import models


class DemoTaskRun(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "En cola"
        COMPLETED = "completed", "Completada"
        FAILED = "failed", "Fallida"

    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(blank=True, null=True)
    message = models.CharField(max_length=240, blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "ejecución de tarea de prueba"
        verbose_name_plural = "ejecuciones de tarea de prueba"

    def __str__(self) -> str:
        return f"Tarea {self.pk or 'nueva'} · {self.get_status_display()}"

from django.utils import timezone

from apps.core.models import DemoTaskRun


def run_demo_task(run_id: int) -> str:
    run = DemoTaskRun.objects.get(pk=run_id)
    run.status = DemoTaskRun.Status.COMPLETED
    run.finished_at = timezone.now()
    run.message = "El worker procesó la tarea desde PostgreSQL."
    run.save(update_fields=["status", "finished_at", "message"])
    return run.message

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_POST
from django_q.tasks import async_task

from apps.core.models import DemoTaskRun


@require_GET
def home(request):
    runs = DemoTaskRun.objects.all()[:8]
    return render(request, "core/home.html", {"runs": runs})


@require_POST
def enqueue_demo_task(request):
    run = DemoTaskRun.objects.create()
    try:
        async_task("apps.core.tasks.run_demo_task", run.pk)
    except Exception:
        run.status = DemoTaskRun.Status.FAILED
        run.message = "No se pudo encolar la tarea. Revisa que el worker esté activo."
        run.save(update_fields=["status", "message"])
        messages.error(request, run.message)
    else:
        messages.success(request, "Tarea agregada a la cola de PostgreSQL.")
    return redirect("home")

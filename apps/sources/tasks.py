from django.db import transaction
from django.utils import timezone

from apps.jobs.models import Job
from apps.sources.collectors import collect
from apps.sources.models import Source


def collect_source(source_id: int) -> dict:
    source = Source.objects.get(pk=source_id, active=True)
    source.last_run_at = timezone.now()
    source.last_error = ""
    source.save(update_fields=["last_run_at", "last_error", "updated_at"])

    try:
        records = collect(source)
        with transaction.atomic():
            for record in records:
                canonical = (
                    Job.objects.filter(fingerprint=record["fingerprint"])
                    .exclude(source=source)
                    .first()
                )
                Job.objects.update_or_create(
                    source=source,
                    external_id=record["external_id"],
                    defaults={**record, "duplicate_of": canonical},
                )
        source.last_success_at = timezone.now()
        source.save(update_fields=["last_success_at", "updated_at"])
    except Exception as exc:
        source.last_error = f"{type(exc).__name__}: {exc}"[:500]
        source.save(update_fields=["last_error", "updated_at"])
        raise

    return {"source": source.name, "received": len(records)}

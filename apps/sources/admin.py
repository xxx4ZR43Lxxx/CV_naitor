from django.contrib import admin, messages
from django_q.tasks import async_task

from apps.sources.models import Source


@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ("name", "platform", "identifier", "active", "last_success_at")
    list_filter = ("platform", "active")
    search_fields = ("name", "identifier")
    readonly_fields = ("last_run_at", "last_success_at", "last_error", "created_at", "updated_at")
    actions = ("queue_collection",)

    @admin.action(description="Encolar recolección de fuentes seleccionadas")
    def queue_collection(self, request, queryset):
        count = 0
        for source in queryset.filter(active=True):
            async_task("apps.sources.tasks.collect_source", source.pk)
            count += 1
        self.message_user(request, f"Se encolaron {count} fuentes.", messages.SUCCESS)

from django.contrib import admin

from apps.core.models import DemoTaskRun


@admin.register(DemoTaskRun)
class DemoTaskRunAdmin(admin.ModelAdmin):
    list_display = ("id", "status", "created_at", "finished_at")
    list_filter = ("status",)
    readonly_fields = ("created_at", "finished_at", "message")

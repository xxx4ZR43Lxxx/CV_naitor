from django.contrib import admin

from apps.jobs.models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "company", "source", "location", "published_at", "duplicate_of")
    list_filter = ("source__platform", "workplace_type")
    search_fields = ("title", "company", "location")
    readonly_fields = ("fingerprint", "first_seen_at", "last_seen_at", "raw_data")

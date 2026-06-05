from django.contrib import admin
from .models import JobApplication


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ("role", "company", "status", "job_type", "date_applied", "deadline", "user")
    list_filter = ("status", "job_type", "date_applied")
    search_fields = ("company", "role", "location")
    date_hierarchy = "date_applied"

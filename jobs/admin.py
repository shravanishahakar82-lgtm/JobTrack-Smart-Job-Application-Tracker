from django.contrib import admin
from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'company_name',
        'job_role',
        'location',
        'job_type',
        'status',
        'applied_date',
    )

    list_filter = (
        'status',
        'job_type',
        'applied_date',
    )

    search_fields = (
        'company_name',
        'job_role',
        'location',
    )

    ordering = ('-applied_date',)
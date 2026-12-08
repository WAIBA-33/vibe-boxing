from django.contrib import admin
from .models import Program


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "discipline",
        "duration",
        "price",
        "is_active",
    )

    list_filter = (
        "discipline",
        "is_active",
    )

    search_fields = (
        "name",
        "description",
    )
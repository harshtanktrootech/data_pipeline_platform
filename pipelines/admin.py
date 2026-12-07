from django.contrib import admin
from pipelines.models import Pipeline


@admin.register(Pipeline)
class PipelineAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "is_active",
        "created_by",
        "created_at",
        "updated_at",
    )

    list_filter = ("is_active",)

    search_fields = (
        "name",
        "created_by__username",
    )
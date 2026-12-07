from django.contrib import admin
from executions.models import PipelineExecution


@admin.register(PipelineExecution)
class PipelineExecutionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "pipeline",
        "file_name",
        "status",
        "total_records",
        "success_records",
        "failed_records",
        "started_at",
        "finished_at",
    )

    list_filter = (
        "status",
        "pipeline",
    )

    search_fields = (
        "file_name",
        "pipeline__name",
    )
from django.contrib import admin
from .models import PipelineExecution, ExecutionError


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


@admin.register(ExecutionError)
class ExecutionErrorAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "execution",
        "row_number",
        "error_message",
        "created_at",
    )

    list_filter = (
        "created_at",
    )

    search_fields = (
        "error_message",
    )
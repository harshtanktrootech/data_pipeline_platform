from django.db import models


class PipelineExecution(models.Model):

    class Status(models.TextChoices):
        RUNNING = "RUNNING", "Running"
        SUCCESS = "SUCCESS", "Success"
        PARTIAL_SUCCESS = "PARTIAL_SUCCESS", "Partial Success"
        FAILED = "FAILED", "Failed"

    pipeline = models.ForeignKey(
        "pipelines.Pipeline",
        on_delete=models.CASCADE,
        related_name="executions",
    )

    file_name = models.CharField(
        max_length=200,
    )

    file_path = models.CharField(
        max_length=300,
    )

    status = models.CharField(
        max_length=30,
        choices=Status.choices,
        default=Status.RUNNING,
    )

    started_at = models.DateTimeField(
        auto_now_add=True,
    )

    finished_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    total_records = models.PositiveIntegerField(
        default=0,
    )

    success_records = models.PositiveIntegerField(
        default=0,
    )

    failed_records = models.PositiveIntegerField(
        default=0,
    )

    error_message = models.TextField(
        blank=True,
        null=True,
    )

    class Meta:
        db_table = "pipeline_executions"
        ordering = ["-started_at"]

    def __str__(self):
        return f"Execution #{self.id} - {self.pipeline.name}"



class ExecutionError(models.Model):

    execution = models.ForeignKey(
        PipelineExecution,
        on_delete=models.CASCADE,
        related_name="errors",
    )

    row_number = models.PositiveIntegerField()

    raw_data = models.JSONField()   # comes data from uploaded file for 
                                    # debugging in Json formate

    error_message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        db_table = "execution_errors"
        ordering = ["row_number"]

    def __str__(self):
        return f"Execution #{self.execution.id} - Row {self.row_number}"
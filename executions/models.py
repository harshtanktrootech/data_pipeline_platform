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
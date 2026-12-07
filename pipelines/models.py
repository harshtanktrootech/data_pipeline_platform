from django.conf import settings
from django.db import models


class Pipeline(models.Model):
    name = models.CharField(
        max_length=150,
        unique=True,
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_pipelines",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        db_table = "pipelines"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name
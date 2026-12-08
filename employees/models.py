from django.db import models
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator,
    RegexValidator,
)


class Employee(models.Model):

    class Department(models.TextChoices):
        IT = "IT", "IT"
        HR = "HR", "HR"
        FINANCE = "FINANCE", "Finance"
        SALES = "SALES", "Sales"
        OPERATIONS = "OPERATIONS", "Operations"

    emp_id = models.CharField(
        max_length=20,
        primary_key=True,
    )

    name = models.CharField(
        max_length=100,
    )

    email = models.EmailField(
        unique=True,
    )

    age = models.PositiveIntegerField(
        validators=[
            MinValueValidator(18),
            MaxValueValidator(65),
        ]
    )

    phone = models.CharField(
        max_length=10,
        unique=True,
        validators=[
            RegexValidator(
                regex=r"^[0-9]{10}$",
                message="Enter a valid phone number.",
            )
        ],
    )

    department = models.CharField(
        max_length=50,
        choices=Department.choices,
    )

    salary = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[
            MinValueValidator(0),
        ],
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        db_table = "employees"
        ordering = ["emp_id"]

    def __str__(self):
        return f"{self.emp_id} - {self.name}"
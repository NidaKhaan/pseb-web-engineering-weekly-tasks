from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    logo = models.ImageField(
        upload_to='department_logos/',
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    designation = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    # Each employee belongs to one department
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='employees'
    )

    joined_at = models.DateField()

    def __str__(self):
        return self.name

class Assignment(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()

    assigned_employees = models.ManyToManyField(
        Employee,
        related_name='assignments',
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
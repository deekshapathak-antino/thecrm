from django.db import models
from django.core.validators import EmailValidator
from django.core.exceptions import ValidationError


class Employee(models.Model):
    """Employee model for HRMS Lite"""
    employee_id = models.CharField(max_length=50, unique=True, db_index=True)
    full_name = models.CharField(max_length=200)
    email = models.EmailField(validators=[EmailValidator()])
    department = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'

    def __str__(self):
        return f"{self.employee_id} - {self.full_name}"

    def clean(self):
        """Additional validation"""
        if not self.employee_id.strip():
            raise ValidationError({'employee_id': 'Employee ID cannot be empty'})
        if not self.full_name.strip():
            raise ValidationError({'full_name': 'Full name cannot be empty'})
        if not self.department.strip():
            raise ValidationError({'department': 'Department cannot be empty'})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


class Attendance(models.Model):
    """Attendance model for tracking employee attendance"""
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']
        unique_together = ['employee', 'date']  # One attendance record per employee per day
        verbose_name = 'Attendance'
        verbose_name_plural = 'Attendances'

    def __str__(self):
        return f"{self.employee.employee_id} - {self.date} - {self.status}"

    def clean(self):
        """Additional validation"""
        if self.status not in [choice[0] for choice in self.STATUS_CHOICES]:
            raise ValidationError({'status': 'Invalid status choice'})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

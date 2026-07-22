from django.contrib.auth.models import User
from django.db import models


class Attendance(models.Model):
    """A single day's attendance record for a student."""

    class Status(models.TextChoices):
        PRESENT = 'Present', 'Present'
        ABSENT = 'Absent', 'Absent'
        LEAVE = 'Leave', 'Leave'
        LATE = 'Late', 'Late'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PRESENT)
    remarks = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']
        constraints = [
            models.UniqueConstraint(fields=['user', 'date'], name='unique_attendance_per_day')
        ]

    def __str__(self):
        return f"{self.user.username} - {self.date} - {self.status}"

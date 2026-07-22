from django.utils import timezone
from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    is_overdue = serializers.BooleanField(read_only=True)

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'priority', 'status',
            'due_date', 'created_at', 'updated_at', 'is_overdue',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError('Task title cannot be empty.')
        return value

    def validate_due_date(self, value):
        if not self.instance and value < timezone.localdate():
            raise serializers.ValidationError('Due date cannot be in the past.')
        return value

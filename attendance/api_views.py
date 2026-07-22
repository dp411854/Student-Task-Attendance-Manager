from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Attendance
from .serializers import AttendanceSerializer


class AttendanceViewSet(viewsets.ModelViewSet):
    """
    Full CRUD REST API for attendance, scoped to the logged-in student.

    GET    /api/attendance/
    POST   /api/attendance/
    GET    /api/attendance/{id}/
    PUT    /api/attendance/{id}/
    DELETE /api/attendance/{id}/
    """
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Attendance.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context

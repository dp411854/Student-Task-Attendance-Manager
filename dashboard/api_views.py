from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from tasks.serializers import TaskSerializer
from attendance.serializers import AttendanceSerializer

from .views import _stats_for


class DashboardAPIView(APIView):
    """GET /api/dashboard/ -- aggregated stats for the current student."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        stats = _stats_for(request.user)
        data = {
            'total_tasks': stats['total_tasks'],
            'completed_tasks': stats['completed_tasks'],
            'pending_tasks': stats['pending_tasks'],
            'attendance_percentage': stats['attendance_percentage'],
            'present_days': stats['present_days'],
            'absent_days': stats['absent_days'],
            'total_days': stats['total_days'],
            'today': stats['today'],
            'upcoming_tasks': TaskSerializer(stats['upcoming_tasks'], many=True).data,
            'todays_attendance': AttendanceSerializer(stats['today_attendance']).data if stats['today_attendance'] else None,
        }
        return Response(data)

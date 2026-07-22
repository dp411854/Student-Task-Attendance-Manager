from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone

from attendance.models import Attendance
from tasks.models import Task


def _stats_for(user):
    today = timezone.localdate()

    tasks_qs = Task.objects.filter(user=user)
    total_tasks = tasks_qs.count()
    completed_tasks = tasks_qs.filter(status=Task.Status.COMPLETED).count()
    pending_tasks = tasks_qs.filter(status=Task.Status.PENDING).count()
    todays_tasks = tasks_qs.filter(due_date=today)
    upcoming_tasks = tasks_qs.filter(
        status=Task.Status.PENDING, due_date__gte=today
    ).order_by('due_date')[:5]

    attendance_qs = Attendance.objects.filter(user=user)
    total_days = attendance_qs.count()
    present_days = attendance_qs.filter(
        status__in=[Attendance.Status.PRESENT, Attendance.Status.LATE]
    ).count()
    absent_days = attendance_qs.filter(status=Attendance.Status.ABSENT).count()
    attendance_percentage = round((present_days / total_days) * 100, 1) if total_days else 0
    today_attendance = attendance_qs.filter(date=today).first()

    recent_tasks = tasks_qs.order_by('-updated_at')[:5]

    return {
        'today': today,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'todays_tasks': todays_tasks,
        'upcoming_tasks': upcoming_tasks,
        'attendance_percentage': attendance_percentage,
        'present_days': present_days,
        'absent_days': absent_days,
        'total_days': total_days,
        'today_attendance': today_attendance,
        'recent_tasks': recent_tasks,
    }


@login_required
def dashboard_index(request):
    context = _stats_for(request.user)
    return render(request, 'dashboard/dashboard.html', context)


def custom_404(request, exception=None):
    return render(request, '404.html', status=404)

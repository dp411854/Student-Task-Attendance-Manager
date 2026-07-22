from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from .forms import AttendanceForm
from .models import Attendance


def _attendance_percentage(user):
    """Present days / total recorded days * 100 (Leave/Late excluded from denominator? see note).

    Per spec: Present Days / Total Working Days * 100. We treat every
    recorded attendance entry as a "working day" and count Present +
    Late as attended.
    """
    records = Attendance.objects.filter(user=user)
    total = records.count()
    if total == 0:
        return 0, 0, 0
    present = records.filter(status__in=[Attendance.Status.PRESENT, Attendance.Status.LATE]).count()
    percentage = round((present / total) * 100, 1)
    return percentage, present, total


@login_required
def attendance_list(request):
    records = Attendance.objects.filter(user=request.user)
    paginator = Paginator(records, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    percentage, present, total = _attendance_percentage(request.user)
    absent = Attendance.objects.filter(user=request.user, status=Attendance.Status.ABSENT).count()

    return render(request, 'attendance/attendance_list.html', {
        'page_obj': page_obj,
        'percentage': percentage,
        'present_days': present,
        'total_days': total,
        'absent_days': absent,
    })


@login_required
def attendance_create(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST, user=request.user)
        if form.is_valid():
            record = form.save(commit=False)
            record.user = request.user
            record.save()
            messages.success(request, 'Attendance recorded successfully.')
            return redirect('attendance:list')
    else:
        form = AttendanceForm(user=request.user)
    return render(request, 'attendance/attendance_form.html', {'form': form, 'is_edit': False})


@login_required
def attendance_update(request, pk):
    record = get_object_or_404(Attendance, pk=pk, user=request.user)
    if request.method == 'POST':
        form = AttendanceForm(request.POST, instance=record, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Attendance updated successfully.')
            return redirect('attendance:list')
    else:
        form = AttendanceForm(instance=record, user=request.user)
    return render(request, 'attendance/attendance_form.html', {'form': form, 'is_edit': True, 'record': record})


@login_required
def attendance_delete(request, pk):
    record = get_object_or_404(Attendance, pk=pk, user=request.user)
    if request.method == 'POST':
        record.delete()
        messages.success(request, 'Attendance record deleted.')
        return redirect('attendance:list')
    return render(request, 'attendance/attendance_confirm_delete.html', {'record': record})

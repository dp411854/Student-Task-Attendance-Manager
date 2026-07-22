from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from .forms import TaskForm
from .models import Task


@login_required
def task_list(request):
    """List, search, filter and sort the current student's tasks."""
    tasks = Task.objects.filter(user=request.user)

    query = request.GET.get('q', '').strip()
    if query:
        tasks = tasks.filter(title__icontains=query)

    priority = request.GET.get('priority', '')
    if priority in dict(Task.Priority.choices):
        tasks = tasks.filter(priority=priority)

    status = request.GET.get('status', '')
    if status in dict(Task.Status.choices):
        tasks = tasks.filter(status=status)

    sort = request.GET.get('sort', 'newest')
    sort_map = {
        'newest': '-created_at',
        'oldest': 'created_at',
        'priority': 'priority',
        'deadline': 'due_date',
    }
    tasks = tasks.order_by(sort_map.get(sort, '-created_at'))

    paginator = Paginator(tasks, 8)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'tasks/task_list.html', {
        'page_obj': page_obj,
        'query': query,
        'priority': priority,
        'status': status,
        'sort': sort,
        'priority_choices': Task.Priority.choices,
        'status_choices': Task.Status.choices,
    })


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, 'Task created successfully.')
            return redirect('tasks:list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form, 'is_edit': False})


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully.')
            return redirect('tasks:list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form, 'is_edit': True, 'task': task})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted.')
        return redirect('tasks:list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})


@login_required
def task_complete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.mark_complete()
    messages.success(request, f'"{task.title}" marked as completed!')
    return redirect(request.META.get('HTTP_REFERER', 'tasks:list'))

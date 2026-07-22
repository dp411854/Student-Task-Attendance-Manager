from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """
    Full CRUD REST API for tasks, scoped to the logged-in student.

    GET    /api/tasks/          list (supports ?search=&priority=&status=&ordering=)
    POST   /api/tasks/          create
    GET    /api/tasks/{id}/     retrieve
    PUT    /api/tasks/{id}/     update
    DELETE /api/tasks/{id}/     delete
    PATCH  /api/tasks/{id}/complete/   mark as completed
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'due_date', 'priority']

    def get_queryset(self):
        qs = Task.objects.filter(user=self.request.user)
        priority = self.request.query_params.get('priority')
        status_param = self.request.query_params.get('status')
        if priority:
            qs = qs.filter(priority=priority)
        if status_param:
            qs = qs.filter(status=status_param)
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['patch'])
    def complete(self, request, pk=None):
        task = self.get_object()
        task.mark_complete()
        return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)

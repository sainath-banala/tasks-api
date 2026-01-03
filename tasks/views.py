from django.shortcuts import render
from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer

# Create your views here.
class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet Provides:
    - GET /api/tasks/ -> list all tasks
    - POST /api/tasks/ -> create new task
    - GET /api/tasks/1 -> get task 1
    - PUT /api/tasks/1 -> update task 1
    - DELETE /api/tasks/1 -> delete task 1
    """
    
    queryset = Task.objects.all().order_by('created_at')

    serializer_class = TaskSerializer

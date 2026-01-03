from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    """
    Serializer converts Tasks objects to Json and Json to Objects
    """
    class Meta:
        model = Task
        # These fields will be included in JSON 
        fields = ['id', 'title', 'description', 'completed', 'created_at', 'updated_at']

        # These fields are automatic and user can't change these
        read_only_fields = ['id', 'created_at', 'updated_at']

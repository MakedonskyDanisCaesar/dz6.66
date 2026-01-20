from rest_framework import serializers
from .models import Project, Task

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('id','title','description','owner','created_at')
        read_only_fields = ('owner','created_at')

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ('id','title','description','status','project','owner','created_at','updated_at')
        read_only_fields = ('owner','created_at','updated_at')

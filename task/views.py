from django.shortcuts import render
from rest_framework.response import Response
from task.models import Category, Tag
from .serializers import TaskListSerializer, TaskDetailSerializer
from .models import Task
from rest_framework import generics, status
from django.db import transaction
from rest_framework.permissions import AllowAny

# Create your views here.

class TaskListApiView(generics.ListCreateAPIView):  
    queryset = Task.objects.all() 
    serializer_class = TaskListSerializer
    authentication_classes = []
    permission_classes = [AllowAny]
    
class TaskDetailApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskDetailSerializer
    lookup_field = 'id'
    authentication_classes = []
    permission_classes = [AllowAny]
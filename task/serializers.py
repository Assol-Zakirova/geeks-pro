from rest_framework import serializers
from .models import Task, Category, Tag

class TaskListSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(
        queryset=Category.objects.all(),
        slug_field='name'
    )
    tags = serializers.SlugRelatedField(
        queryset=Tag.objects.all(),
        slug_field='name',
        many=True)
    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'category', 'tags']
        
class TaskDetailSerializer(serializers.ModelSerializer):
    category = serializers.StringRelatedField()
    tags = serializers.StringRelatedField(many=True)
    class Meta:
        model = Task
        fields = '__all__'
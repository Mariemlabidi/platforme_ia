from rest_framework import serializers
from rest_framework_mongoengine import serializers as mongo_serializers
from datetime import datetime

from apps.core.models import (
    Client, Project
)


class ClientSerializer(mongo_serializers.DocumentSerializer):
    """Serializer pour les clients"""
    projects_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Client
        fields = '__all__'
        read_only_fields = ('user_id', 'created_at', 'updated_at')
    
    def get_projects_count(self, obj):
        """Nombre de projets du client"""
        return Project.objects.filter(client=obj).count()
    
    def update(self, instance, validated_data):
        """Mise à jour avec timestamp"""
        validated_data['updated_at'] = datetime.now()
        return super().update(instance, validated_data)

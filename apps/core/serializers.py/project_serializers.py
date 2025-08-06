from rest_framework import serializers
from rest_framework_mongoengine import serializers as mongo_serializers
from datetime import datetime

from .apps.core.models import (
    Client, Project,fileUploads
)

class ProjectSerializer(mongo_serializers.DocumentSerializer):
    
    client_name = serializers.SerializerMethodField()
    progress_percentage = serializers.SerializerMethodField()
    files_count = serializers.SerializerMethodField()
    content_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Project
        fields = '__all__'
        read_only_fields = ('project_id', 'created_at', 'updated_at', 'completed_at')
    
    def get_client_name(self, obj):
        """Nom du client"""
        return obj.client.company_name if obj.client else None
    
    def get_progress_percentage(self, obj):
        """Pourcentage de progression basé sur le statut"""
        status_progress = {
            'DRAFT': 10,
            'PENDING': 25,
            'IN_PROGRESS': 60,
            'REVIEW': 85,
            'COMPLETED': 100,
            'CANCELLED': 0
        }
        return status_progress.get(obj.status, 0)
    
    def get_files_count(self, obj):
        """Nombre de fichiers uploadés"""
        return fileUploads.objects.filter(project=obj).count()
    
    # def get_content_count(self, obj):
      #  """Nombre de contenus générés"""
       # return GeneratedContent.objects.filter(project=obj).count()
    
    def update(self, instance, validated_data):
        """Mise à jour avec timestamp"""
        validated_data['updated_at'] = datetime.now()
        
        # Si le statut passe à COMPLETED, mettre la date
        if validated_data.get('status') == 'COMPLETED' and instance.status != 'COMPLETED':
            validated_data['completed_at'] = datetime.now()
        
        return super().update(instance, validated_data)
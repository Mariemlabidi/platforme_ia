from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_mongoengine import viewsets as mongo_viewsets
from django.contrib.auth import get_user_model
from datetime import datetime
import uuid

from .models import (
    Client, Project, FileUpload, AIAnalysis, GeneratedContent,
    SocialMediaAccount, SocialMediaPost, Website, Application,
    ProjectStats, Notification
)
from .serializers import (
    ClientSerializer, ProjectSerializer, FileUploadSerializer,
    AIAnalysisSerializer, GeneratedContentSerializer, SocialMediaAccountSerializer,
    SocialMediaPostSerializer, WebsiteSerializer, ApplicationSerializer,
    ProjectStatsSerializer, NotificationSerializer
)

class ProjectViewSet(mongo_viewsets.ModelViewSet):
   
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Filtrer les projets selon l'utilisateur"""
        if self.request.user.is_staff:
            return Project.objects.all()
        
        # Récupérer le client associé à l'utilisateur
        try:
            client = Client.objects.get(user_id=self.request.user.id)
            return Project.objects.filter(client=client)
        except Client.DoesNotExist:
            return Project.objects.none()
    
    def perform_create(self, serializer):
        """Créer un projet avec les bonnes associations"""
        try:
            client = Client.objects.get(user_id=self.request.user.id)
            project = serializer.save(client=client)
            
            # Créer les statistiques du projet
            ProjectStats.objects.create(project=project)
            
            # Créer une notification
            Notification.objects.create(
                client=client,
                project=project,
                notification_type='PROJECT_UPDATE',
                title=f'Nouveau projet créé',
                message=f'Le projet "{project.name}" a été créé avec succès.'
            )
        except Client.DoesNotExist:
            raise serializers.ValidationError("Profil client non trouvé")
    
    def perform_update(self, serializer):
        """Mettre à jour avec notification"""
        instance = serializer.save(updated_at=datetime.now())
        
        # Notifier si le statut a changé
        if 'status' in serializer.validated_data:
            Notification.objects.create(
                client=instance.client,
                project=instance,
                notification_type='PROJECT_UPDATE',
                title=f'Statut projet mis à jour',
                message=f'Le projet "{instance.name}" est maintenant: {instance.get_status_display()}'
            )
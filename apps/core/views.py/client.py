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

User = get_user_model()

class ClientViewSet(mongo_viewsets.ModelViewSet):
    """CRUD pour les clients"""
    queryset = Client.objects.all()
    serializer_class = ClientSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Filtrer par utilisateur connecté"""
        if self.request.user.is_staff:
            return Client.objects.all()
        return Client.objects.filter(user_id=self.request.user.id)
    
    def perform_create(self, serializer):
        """Associer le client à l'utilisateur connecté"""
        serializer.save(user_id=self.request.user.id)
    
    @action(detail=True, methods=['get'])
    def projects(self, request, pk=None):
        """Récupérer tous les projets d'un client"""
        client = self.get_object()
        projects = Project.objects.filter(client=client)
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        """Statistiques globales du client"""
        client = self.get_object()
        projects = Project.objects.filter(client=client)
        
        stats = {
            'total_projects': projects.count(),
            'active_projects': projects.filter(status__in=['PENDING', 'IN_PROGRESS']).count(),
            'completed_projects': projects.filter(status='COMPLETED').count(),
            'total_content_generated': GeneratedContent.objects.filter(project__in=projects).count(),
            'total_social_posts': SocialMediaPost.objects.filter(project__in=projects).count(),
            'websites_created': Website.objects.filter(project__in=projects).count(),
            'apps_created': Application.objects.filter(project__in=projects).count(),
        }
        
        return Response(stats)


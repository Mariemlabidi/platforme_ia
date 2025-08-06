from mongoengine import Document, EmbeddedDocument, fields
from django.contrib.auth.models import AbstractUser
from datetime import datetime
import uuid

class Project(Document):
    """Projet client principal"""
    PROJECT_TYPES = [
        ('WEBSITE', 'Création de site'),
        ('APP', 'Développement d\'application'),
        ('CONTENT', 'Génération de contenu'),
        ('SOCIAL_MEDIA', 'Gestion réseaux sociaux'),
        ('COMPLETE', 'Projet complet')
    ]
    
    STATUS_CHOICES = [
        ('DRAFT', 'Brouillon'),
        ('PENDING', 'En attente'),
        ('IN_PROGRESS', 'En cours'),
        ('REVIEW', 'En révision'),
        ('COMPLETED', 'Terminé'),
        ('CANCELLED', 'Annulé')
    ]
    
    project_id = fields.StringField(max_length=50, required=True, unique=True, default=lambda: str(uuid.uuid4())[:8])
    client = fields.ReferenceField(Client, required=True)
    name = fields.StringField(max_length=200, required=True)
    description = fields.StringField(max_length=1000)
    project_type = fields.StringField(max_length=20, choices=PROJECT_TYPES, required=True)
    status = fields.StringField(max_length=20, choices=STATUS_CHOICES, default='DRAFT')
    budget = fields.DecimalField(min_value=0, precision=2)
    deadline = fields.DateTimeField()
    requirements = fields.StringField(max_length=2000)
    target_audience = fields.StringField(max_length=500)
    brand_guidelines = fields.StringField(max_length=1000)
    created_at = fields.DateTimeField(default=datetime.now)
    updated_at = fields.DateTimeField(default=datetime.now)
    completed_at = fields.DateTimeField()
    
    meta = {
        'collection': 'projects',
        'indexes': ['client', 'project_type', 'status', 'created_at']
    }
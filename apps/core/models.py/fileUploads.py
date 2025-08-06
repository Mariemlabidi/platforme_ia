from mongoengine import Document, EmbeddedDocument, fields
from django.contrib.auth.models import AbstractUser
from datetime import datetime
import uuid
class FileUpload(Document):
    
    FILE_TYPES = [
        ('IMAGE', 'Image'),
        ('VIDEO', 'Vidéo'),
        ('DOCUMENT', 'Document'),
        ('PRODUCT_SHEET', 'Fiche produit'),
        ('LOGO', 'Logo'),
        ('OTHER', 'Autre')
    ]
    
    project = fields.ReferenceField(Project, required=True)
    file_name = fields.StringField(max_length=255, required=True)
    original_name = fields.StringField(max_length=255, required=True)
    file_type = fields.StringField(max_length=20, choices=FILE_TYPES, required=True)
    file_size = fields.IntField(required=True) 
    file_path = fields.StringField(max_length=500, required=True)
    file_url = fields.URLField()
    mime_type = fields.StringField(max_length=100)
    description = fields.StringField(max_length=500)
    is_processed = fields.BooleanField(default=False)
    uploaded_at = fields.DateTimeField(default=datetime.now)
    
    meta = {
        'collection': 'file_uploads',
        'indexes': ['project', 'file_type', 'uploaded_at']
    }
from mongoengine import Document, EmbeddedDocument, fields
from django.contrib.auth.models import AbstractUser
from datetime import datetime
import uuid
class SocialMediaAccount(Document):
    """Comptes réseaux sociaux des clients"""
    PLATFORMS = [
        ('FACEBOOK', 'Facebook'),
        ('INSTAGRAM', 'Instagram'),
        ('TWITTER', 'Twitter/X'),
        ('LINKEDIN', 'LinkedIn'),
        ('TIKTOK', 'TikTok'),
        ('YOUTUBE', 'YouTube')
    ]
    
    client = fields.ReferenceField(Client, required=True)
    platform = fields.StringField(max_length=20, choices=PLATFORMS, required=True)
    account_name = fields.StringField(max_length=100, required=True)
    account_id = fields.StringField(max_length=100)
    access_token = fields.StringField(max_length=500)  
    refresh_token = fields.StringField(max_length=500)
    token_expires_at = fields.DateTimeField()
    is_active = fields.BooleanField(default=True)
    is_connected = fields.BooleanField(default=False)
    last_sync = fields.DateTimeField()
    created_at = fields.DateTimeField(default=datetime.now)
    
    meta = {
        'collection': 'social_media_accounts',
        'indexes': ['client', 'platform'],
        'ordering': ['-created_at']
    } 
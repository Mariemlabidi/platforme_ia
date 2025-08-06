from mongoengine import Document, EmbeddedDocument, fields
from django.contrib.auth.models import AbstractUser
from datetime import datetime
import uuid
class Client(Document):
    
    user_id = fields.IntField(required=True, unique=True)  
    company_name = fields.StringField(max_length=200, required=True)

    company_type = fields.StringField(max_length=100, choices=[
        'PME_INDUSTRIELLE', 'TEXTILE', 'AGROALIMENTAIRE', 
        'ARTISAN', 'MARQUE_LOCALE', 'AGENCE_DIGITALE', 'AUTRE'
    ], required=True)
    
    sector = fields.StringField(max_length=100)
    description = fields.StringField(max_length=1000)
    website = fields.URLField()
    logo_url = fields.URLField()
    contact_email = fields.EmailField(required=True)
    contact_phone = fields.StringField(max_length=20)
    address = fields.StringField(max_length=500)
    created_at = fields.DateTimeField(default=datetime.now)
    updated_at = fields.DateTimeField(default=datetime.now)
    is_active = fields.BooleanField(default=True)
    
    meta = {
        'collection': 'clients',
        'indexes': ['user_id', 'company_name', 'company_type']
    }




 
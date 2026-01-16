"""
Vercel serverless function for Django application
This file handles all requests and routes them to Django WSGI application
"""
import os
import sys
from pathlib import Path

# Add project root to Python path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hrms_lite.settings')

# Import Django WSGI application
from django.core.wsgi import get_wsgi_application

# Get WSGI application - this is what Vercel will use
application = get_wsgi_application()

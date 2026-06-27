import os
import sys
from django.conf import settings
from django.core.management import execute_from_command_line

# Configure minimal Django settings directly
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='your-secret-key',
        ROOT_URLCONF='urls',  # Points to urls.py in this same directory
        MIDDLEWARE=[
            'corsheaders.middleware.CorsMiddleware',
            'django.middleware.common.CommonMiddleware',
        ],
        INSTALLED_APPS=[
            'corsheaders',
        ],
        # Allow requests from any origin (e.g., our local static HTML file)
        CORS_ALLOW_ALL_ORIGINS=True,
    )

if __name__ == '__main__':
    # Start the Django development server
    execute_from_command_line(sys.argv)

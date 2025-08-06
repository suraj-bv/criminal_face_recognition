# settings.py

INSTALLED_APPS = [
    ...
    'corsheaders',  # for cross-origin requests
    'recognition',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    ...
]

CORS_ORIGIN_ALLOW_ALL = True  # For development only

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Add this if you're serving media in dev
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# urls.py
from django.contrib import admin
from django.urls import path
from recognition.views import recognize_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/recognize/', recognize_view),  # image recognition endpoint
]

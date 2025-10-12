from django.contrib import admin
from django.urls import path, include # Import include
urlpatterns = [
        path('admin/', admin.site.urls), # Add admin path
        path('', include('predictor.urls')), # Include app's urls
    ]
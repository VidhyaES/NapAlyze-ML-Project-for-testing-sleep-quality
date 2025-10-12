from django.urls import path
from . import views # Use relative import
urlpatterns = [
        path('home/', views.home, name="home"), # Changed to 'home/' for clarity
        path('', views.home, name="index.html"), # Optional: for accessing directly at app root
    ]
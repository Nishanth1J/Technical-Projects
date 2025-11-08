"""bugtracker_project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from projects_app.views import ProjectViewSet
from bugs_app.views import BugViewSet

# Set up DRF router for API endpoints
router = DefaultRouter()
router.register(r'projects', ProjectViewSet)
router.register(r'bugs', BugViewSet)

# Single urlpatterns list
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('projects_app.urls')),  # Routes to home, createproject
    path('bug/', include('bugs_app.urls')),  # Routes to bug list, add, delete
    path('api/', include(router.urls)),      # API endpoints: /api/projects/, /api/bugs/
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),  # DRF auth URLs
    path('accounts/', include('accounts.urls')),
]
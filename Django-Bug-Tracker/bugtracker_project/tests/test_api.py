import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from projects_app.models import Project
from bugs_app.models import Bug

@pytest.mark.django_db
class TestProjectAPI:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.client.login(username='testuser', password='testpass123')
        # Get CSRF token
        response = self.client.get('/api-auth/login/')
        self.client.credentials(HTTP_X_CSRFTOKEN=response.cookies.get('csrftoken', ''))

    def test_create_project(self):
        data = {
            "name": "Test Project",
            "organization_name": "Test Org",
            "technology": "Django"
        }
        response = self.client.post('/api/projects/', data, format='json')
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['name'] == "Test Project"
        assert Project.objects.count() == 1
    # ... other project tests ...

@pytest.mark.django_db
class TestBugAPI:
    def setup_method(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.client.login(username='testuser', password='testpass123')
        self.project = Project.objects.create(name="Test Project", organization_name="Test Org", technology="Django")
        # Get CSRF token
        response = self.client.get('/api-auth/login/')
        self.client.credentials(HTTP_X_CSRFTOKEN=response.cookies.get('csrftoken', ''))

    def test_create_bug(self):
        data = {
            "project": self.project.id,
            "name": "Test Bug",
            "desc": "Bug description",
            "priority": "HI",
            "state": "UN"
        }
        response = self.client.post('/api/bugs/', data, format='json')
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['name'] == "Test Bug"
        assert Bug.objects.count() == 1
    # ... other bug tests ...
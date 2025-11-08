from django.urls import path
from projects_app import views

urlpatterns = [
    path('', views.home, name='home'),                # http://127.0.0.1:8000/
    path('createproject/', views.add_project, name='addproject')  # http://127.0.0.1:8000/createproject/
]
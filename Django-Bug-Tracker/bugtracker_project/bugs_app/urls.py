from django.urls import path
from bugs_app import views

urlpatterns = [
    path('<int:id>/', views.list_bugs, name='bug_list'),  # http://127.0.0.1:8000/bug/<id>/
    path('addbug/<int:project_id>/', views.bug_add, name='bugform'),  # http://127.0.0.1:8000/bug/addbug/<project_id>/
    path('delete/<int:project_id>/<int:bug_id>', views.bug_delete, name='bug_delete')  # http://127.0.0.1:8000/bug/delete/<project_id>/<bug_id>
]
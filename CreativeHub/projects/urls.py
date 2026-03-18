from django.urls import path
from . import views

urlpatterns = [
    path('', views.project_list, name='project_list'),
    path('create/', views.project_create, name='project_create'),
    path('<int:pk>/', views.project_detail, name='project_detail'),
    path('<int:pk>/edit/', views.project_update, name='project_update'),
    path('<int:pk>/delete/', views.project_delete, name='project_delete'),
    path('<int:pk>/publish/', views.publish_project, name='publish_project'),
    path('<int:project_pk>/upload/', views.upload_file, name='upload_file'),
    path('<int:project_pk>/add_member/', views.add_member, name='add_member'),
]
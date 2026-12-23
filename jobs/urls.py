from django.urls import path
from . import views


urlpatterns = [

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Add Application
    path('add/', views.add_job, name='add_job'),

    # View Application Details
    path(
        'job/<int:job_id>/',
        views.job_detail,
        name='job_detail'
    ),

    # Edit Application
    path(
        'edit/<int:job_id>/',
        views.edit_job,
        name='edit_job'
    ),

    # Delete Application
    path(
        'delete/<int:job_id>/',
        views.delete_job,
        name='delete_job'
    ),

]
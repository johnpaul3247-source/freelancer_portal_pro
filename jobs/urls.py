from django.urls import path
from .views import *

urlpatterns = [

    path(
        'jobs/',
        all_jobs,
        name='jobs'
    ),

    path(
        'create-job/',
        create_job,
        name='create_job'
    ),

    path(
        'edit-job/<int:job_id>/',
        edit_job,
        name='edit_job'
    ),
]
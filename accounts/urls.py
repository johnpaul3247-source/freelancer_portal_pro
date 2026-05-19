from django.urls import path
from .views import *

urlpatterns = [

    path(
        '',
        home,
        name='home'
    ),

    path(
        'login/',
        user_login,
        name='login'
    ),

    path(
        'logout/',
        user_logout,
        name='logout'
    ),

    path(
        'client-dashboard/',
        client_dashboard,
        name='client_dashboard'
    ),

    path(
        'freelancer-dashboard/',
        freelancer_dashboard,
        name='freelancer_dashboard'
    ),

    path(
        'reports/',
        reports,
        name='reports'
    ),
    
    path(
       'find-work/',
       find_work,
       name='find_work'
    ),
    
    path(
       'my-jobs/',
       my_jobs,
       name='my_jobs'
    ),
    
    path(
       'find-talent/',
       find_talent,
       name='find_talent'
    ),
    
    path('register/', choose_role, name='register'),
    path('register/client/', register_client),
    path('register/freelancer/', register_freelancer),
]
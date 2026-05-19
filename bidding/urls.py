from django.urls import path
from .views import *

urlpatterns = [

    path(
        'bid/<int:job_id>/',
        place_bid,
        name='place_bid'
    ),

    path(
        'accept-bid/<int:bid_id>/',
        accept_bid,
        name='accept_bid'
    ),

    path(
        'reject-bid/<int:bid_id>/',
        reject_bid,
        name='reject_bid'
    ),
    
    path(
        'complete-job/<int:bid_id>/',
       complete_job,
       name='complete_job'
    ),
]
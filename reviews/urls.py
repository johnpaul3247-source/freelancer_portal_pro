from django.urls import path
from .views import *

urlpatterns = [

    path(
        'add-review/<int:bid_id>/',
        add_review,
        name='add_review'
    ),
]
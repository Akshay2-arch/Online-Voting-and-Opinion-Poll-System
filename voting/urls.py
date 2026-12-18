from django.urls import path
from . import views


urlpatterns = [
    path(
        'create/',
        views.create_election,
        name='create_election'
    ),

    path(
        '',
        views.election_list,
        name='election_list'
    ),
]
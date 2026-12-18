
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home_page'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path(
        'officer-dashboard/',
        views.officer_dashboard,
        name='officer_dashboard'
    ),
    path('vote/', views.vote_view, name='vote'),
       
]
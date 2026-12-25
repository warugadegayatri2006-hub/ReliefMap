
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('map/', views.disaster_map, name='map'),
    path('requests/', views.help_requests, name='requests'),
    path('resources/', views.resources, name='resources'),
    path('volunteer/', views.volunteer, name='volunteer'),
    path('profile/', views.profile, name='profile'),
    path('register/', views.register_user, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('dashboard/', views.dashboard, name='dashboard'),
]

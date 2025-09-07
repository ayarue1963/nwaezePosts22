from django.urls import path
from .views import create_post, post_list,home
from . import views

urlpatterns = [
    # path('', views.home, name='home'),
    path('posts/', views.post_list, name='post_list'),
    path('create/', create_post, name='create_post'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('contactus/', views.contactus, name='contactus'),
]


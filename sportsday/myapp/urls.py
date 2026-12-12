from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/register/', views.register_event, name='register_event'),
    path('api/registrations/', views.list_registrations, name='list_registrations'),
]

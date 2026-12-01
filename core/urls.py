from django.urls import path

from . import views

urlpatterns = [
    path('', views.trip_list, name='trip_list'),
    path('trips/add/', views.trip_add, name='trip_add'),
]

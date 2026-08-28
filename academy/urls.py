from django.urls import path
from . import views

urlpatterns = [
    path('', views.academy_home, name='academy_home'),
]
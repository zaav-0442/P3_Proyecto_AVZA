from django.urls import path
from . import views

urlpatterns = [
    path('', views.conocenos, name='conocenos'),
]
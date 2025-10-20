from django.urls import path
from . import views

urlpatterns = [
    path('', views.assessments_home, name='assessments_home'),
]

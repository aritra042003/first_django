from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='main'),
    path('core/', views.core, name='core'),
    path('core/details/<int:id>', views.details, name='details'),
    path('testing/', views.testing, name='testing'), 
]
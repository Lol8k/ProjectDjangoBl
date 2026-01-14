from django.urls import path
from web import views

urlpatterns = [
    path('', views.main, name='main'),
    path('main/', views.main, name='main'),
    path('contact/', views.contact, name='contact'),
]
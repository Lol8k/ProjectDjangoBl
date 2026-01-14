from django.urls import path
from account import views
from .views import Register

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('register/', Register.as_view(), name='register'),
]

from django.urls import path
from .views import AuthView


urlpatterns = [
    path('register/', AuthView.as_view(), name='auth_register'),
    path('login/', AuthView.as_view(), name='auth_login'),
]
from django.urls import path
from .views import AccountDeposit


urlpatterns = [
    path('register/', AccountDeposit, name='account_deposit'),
]
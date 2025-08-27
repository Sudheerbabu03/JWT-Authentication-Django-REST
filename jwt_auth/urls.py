from django.contrib import admin
from django.urls import path
from jwt_auth.views import LoginView,Registrationview,TestAuth
urlpatterns = [
    path('registration/',Registrationview.as_view(),name='registration'),
    path('login/',LoginView.as_view(),name='login'),
    path('auth_data/',TestAuth.as_view(),name='auth-data'),
]
from sample_app.views import *
from django.urls import path

urlpatterns = [
    path("registration/",UserRegistration.as_view()),
    path("login/",UserLogin.as_view()),
    path("userdetails/",UserDetails.as_view()),
    path('logout/',UserLogout.as_view())
]
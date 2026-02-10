from auth_app import views
from django.urls import path


urlpatterns = [

    path('register/',views.User_registration.as_view()),
    path("login/",views.User_login.as_view()),
    path('user/',views.User_details.as_view()),
    path('logout/',views.Logout.as_view()),
  
]
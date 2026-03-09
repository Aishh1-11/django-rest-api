from django.urls import path
from .views import *

urlpatterns = [
    
    path("employee/",Employee.as_view(),name="employee"),
    path("employeedetail/<int:id>/",EmployeeDetail.as_view(),name="employeedetail"),
    path("userregistration/",UserRegistration.as_view(),name ="UserRegistration"),
    path("userdetails/",UserDetails.as_view(),name="userdetails"),
    path("userlogin/",UserLogin.as_view(),name="userlogin"),

]
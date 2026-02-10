from django.urls import path
from .views import *

urlpatterns = [
    
    path("employee/",Employee.as_view(),name="employee"),
    path("employeedetail/<int:id>/",EmployeeDetail.as_view(),name="employeedetail")
]
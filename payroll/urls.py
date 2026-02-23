from django.urls import path
from .views import EmployeeListCreate, EmployeeDetail

urlpatterns = [
    path('employees/', EmployeeListCreate.as_view(), name='employee-list'),
    path('employees/<int:pk>/', EmployeeDetail.as_view(), name='employee-detail'),
]
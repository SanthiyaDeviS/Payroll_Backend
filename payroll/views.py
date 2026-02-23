from rest_framework import generics
from .models import Employee
from .serializers import EmployeeSerializer

# This view handles both GET (list all) and POST (create new)
class EmployeeListCreate(generics.ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

# This view handles GET, PUT (update), and DELETE for a single employee
class EmployeeDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
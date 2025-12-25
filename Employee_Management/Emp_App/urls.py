from django.urls import path
from .views import ( add_employee,display_employee,update_employee,delete_employee )

urlpatterns = [
    path('add_emp/',add_employee,name='Add_Employee'),
    path('display_emp/',display_employee,name='Display_Employee'),
    path('update_emp/<int:pk>/',update_employee,name='Update_Employee'),
    path('delete_emp/<int:pk>/',delete_employee,name='Delete_Employee')
]
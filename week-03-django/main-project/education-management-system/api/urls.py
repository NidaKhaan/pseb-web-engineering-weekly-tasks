from django.urls import path
from . import views

urlpatterns = [
    # Department API
    path('departments/', views.department_list, name='api_department_list'),
    path('departments/<int:pk>/', views.department_detail, name='api_department_detail'),

    # Employee API
    path('employees/', views.employee_list, name='api_employee_list'),
    path('employees/<int:pk>/', views.employee_detail, name='api_employee_detail'),
]
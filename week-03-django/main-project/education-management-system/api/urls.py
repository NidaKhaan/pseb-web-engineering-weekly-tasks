
from django.urls import path
from . import views

urlpatterns = [
    path('departments/', views.department_list, name='api_department_list'),
    path(
        'departments/<int:pk>/',
        views.department_detail,
        name='api_department_detail'
    ),
]

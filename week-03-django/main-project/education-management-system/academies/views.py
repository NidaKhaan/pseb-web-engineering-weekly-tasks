from django.shortcuts import render
from .models import Department, Employee


def department_list(request):
    departments = Department.objects.all().order_by('name')

    return render(
        request,
        'academies/department_list.html',
        {'departments': departments}
    )


def employee_list(request):
    employees = Employee.objects.select_related(
        'department'
    ).all().order_by('name')

    return render(
        request,
        'academies/employee_list.html',
        {'employees': employees}
    )
def dashboard(request):
    department_count = Department.objects.count()
    employee_count = Employee.objects.count()

    context = {
        'department_count': department_count,
        'employee_count': employee_count,
    }

    return render(request, 'academies/dashboard.html', context)

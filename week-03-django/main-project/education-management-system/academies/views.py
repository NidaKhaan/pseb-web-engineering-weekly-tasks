from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import DepartmentForm, EmployeeForm
from .models import Department, Employee


def dashboard(request):
    department_count = Department.objects.count()
    employee_count = Employee.objects.count()

    context = {
        'department_count': department_count,
        'employee_count': employee_count,
    }

    return render(request, 'academies/dashboard.html', context)


# List Departments
def department_list(request):
    departments = Department.objects.all().order_by('name')

    return render(
        request,
        'academies/department_list.html',
        {'departments': departments}
    )


# Create Department
def department_create(request):
    form = DepartmentForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Department added successfully!')
        return redirect('department_list')

    return render(request, 'academies/department_form.html', {
        'form': form,
        'title': 'Add Department'
    })


# Edit Department
def department_edit(request, pk):
    department = get_object_or_404(Department, pk=pk)

    form = DepartmentForm(request.POST or None, instance=department)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Department updated successfully!')
        return redirect('department_list')

    return render(request, 'academies/department_form.html', {
        'form': form,
        'title': 'Edit Department'
    })


# Delete Department
def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        department.delete()
        messages.success(request, 'Department deleted successfully!')
        return redirect('department_list')

    return render(request, 'academies/confirm_delete.html', {
        'object': department,
        'title': 'Delete Department'
    })


# List Employees
def employee_list(request):
    employees = Employee.objects.select_related(
        'department'
    ).all().order_by('name')

    return render(
        request,
        'academies/employee_list.html',
        {'employees': employees}
    )


# Create Employee
def employee_create(request):
    form = EmployeeForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Employee added successfully!')
        return redirect('employee_list')

    return render(request, 'academies/employee_form.html', {
        'form': form,
        'title': 'Add Employee'
    })


# Edit Employee
def employee_edit(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    form = EmployeeForm(request.POST or None, instance=employee)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Employee updated successfully!')
        return redirect('employee_list')

    return render(request, 'academies/employee_form.html', {
        'form': form,
        'title': 'Edit Employee'
    })


# Delete Employee
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Employee deleted successfully!')
        return redirect('employee_list')

    return render(request, 'academies/confirm_delete.html', {
        'object': employee,
        'title': 'Delete Employee'
    })
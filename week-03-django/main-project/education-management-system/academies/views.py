from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required

from .forms import DepartmentForm, EmployeeForm, AssignmentForm
from .models import Department, Employee, Assignment


# ==============================
# DASHBOARD
# ==============================

@login_required
def dashboard(request):
    department_count = Department.objects.count()
    employee_count = Employee.objects.count()
    assignment_count = Assignment.objects.count()

    context = {
        'department_count': department_count,
        'employee_count': employee_count,
        'assignment_count': assignment_count,
    }

    return render(request, 'academies/dashboard.html', context)


# ==============================
# DEPARTMENT MANAGEMENT
# ==============================

@login_required
@permission_required('academies.view_department', raise_exception=True)
def department_list(request):
    departments = Department.objects.all().order_by('name')

    return render(request, 'academies/department_list.html', {
        'departments': departments
    })


@login_required
@permission_required('academies.add_department', raise_exception=True)
def department_create(request):
    form = DepartmentForm(
        request.POST or None,
        request.FILES or None
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Department added successfully!')
        return redirect('department_list')

    return render(request, 'academies/department_form.html', {
        'form': form,
        'title': 'Add Department'
    })


@login_required
@permission_required('academies.change_department', raise_exception=True)
def department_edit(request, pk):
    department = get_object_or_404(Department, pk=pk)

    form = DepartmentForm(
        request.POST or None,
        request.FILES or None,
        instance=department
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Department updated successfully!')
        return redirect('department_list')

    return render(request, 'academies/department_form.html', {
        'form': form,
        'title': 'Edit Department'
    })


@login_required
@permission_required('academies.delete_department', raise_exception=True)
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


# ==============================
# EMPLOYEE MANAGEMENT
# ==============================

@login_required
@permission_required('academies.view_employee', raise_exception=True)
def employee_list(request):
    employees = Employee.objects.select_related(
        'department'
    ).all().order_by('name')

    return render(request, 'academies/employee_list.html', {
        'employees': employees
    })


@login_required
@permission_required('academies.add_employee', raise_exception=True)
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


@login_required
@permission_required('academies.change_employee', raise_exception=True)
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


@login_required
@permission_required('academies.delete_employee', raise_exception=True)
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


# ==============================
# ASSIGNMENT MANAGEMENT
# ==============================

@login_required
@permission_required('academies.view_assignment', raise_exception=True)
def assignment_list(request):
    assignments = Assignment.objects.prefetch_related(
        'assigned_employees'
    ).all().order_by('-created_at')

    return render(request, 'academies/assignment_list.html', {
        'assignments': assignments
    })


@login_required
@permission_required('academies.add_assignment', raise_exception=True)
def assignment_create(request):
    form = AssignmentForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Assignment created successfully!')
        return redirect('assignment_list')

    return render(request, 'academies/assignment_form.html', {
        'form': form,
        'title': 'Create Assignment'
    })


@login_required
@permission_required('academies.view_assignment', raise_exception=True)
def assignment_detail(request, pk):
    assignment = get_object_or_404(
        Assignment.objects.prefetch_related('assigned_employees'),
        pk=pk
    )

    return render(request, 'academies/assignment_detail.html', {
        'assignment': assignment
    })


@login_required
@permission_required('academies.change_assignment', raise_exception=True)
def assignment_edit(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)

    form = AssignmentForm(
        request.POST or None,
        instance=assignment
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Assignment updated successfully!')
        return redirect('assignment_list')

    return render(request, 'academies/assignment_form.html', {
        'form': form,
        'title': 'Edit Assignment'
    })


@login_required
@permission_required('academies.delete_assignment', raise_exception=True)
def assignment_delete(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)

    if request.method == 'POST':
        assignment.delete()
        messages.success(request, 'Assignment deleted successfully!')
        return redirect('assignment_list')

    return render(request, 'academies/confirm_delete.html', {
        'object': assignment,
        'title': 'Delete Assignment'
    })

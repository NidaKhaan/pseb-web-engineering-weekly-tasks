from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import BasePermission
from rest_framework.response import Response
from rest_framework import status

from academies.models import Department, Employee
from .serializers import DepartmentSerializer, EmployeeSerializer


class DepartmentAPIPermission(BasePermission):
    permission_map = {
        'GET': 'academies.view_department',
        'POST': 'academies.add_department',
        'PUT': 'academies.change_department',
        'DELETE': 'academies.delete_department',
    }

    def has_permission(self, request, view):
        permission = self.permission_map.get(request.method)
        return (
            request.user.is_authenticated
            and permission is not None
            and request.user.has_perm(permission)
        )


class EmployeeAPIPermission(BasePermission):
    permission_map = {
        'GET': 'academies.view_employee',
        'POST': 'academies.add_employee',
        'PUT': 'academies.change_employee',
        'DELETE': 'academies.delete_employee',
    }

    def has_permission(self, request, view):
        permission = self.permission_map.get(request.method)
        return (
            request.user.is_authenticated
            and permission is not None
            and request.user.has_perm(permission)
        )


@api_view(['GET', 'POST'])
@permission_classes([DepartmentAPIPermission])
def department_list(request):
    if request.method == 'GET':
        departments = Department.objects.all()
        serializer = DepartmentSerializer(departments, many=True)
        return Response(serializer.data)

    serializer = DepartmentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([DepartmentAPIPermission])
def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'GET':
        serializer = DepartmentSerializer(department)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = DepartmentSerializer(department, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    department.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['GET', 'POST'])
@permission_classes([EmployeeAPIPermission])
def employee_list(request):
    if request.method == 'GET':
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)

    serializer = EmployeeSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([EmployeeAPIPermission])
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'GET':
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = EmployeeSerializer(employee, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    employee.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
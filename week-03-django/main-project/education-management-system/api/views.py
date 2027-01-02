from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import BasePermission
from rest_framework.response import Response
from rest_framework import status

from academies.models import Department
from .serializers import DepartmentSerializer


class DepartmentAPIPermission(BasePermission):

    permission_map = {
        'GET': 'academies.view_department',
        'POST': 'academies.add_department',
        'PUT': 'academies.change_department',
        'PATCH': 'academies.change_department',
        'DELETE': 'academies.delete_department',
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

        return Response(serializer.data, status=status.HTTP_200_OK)

    serializer = DepartmentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([DepartmentAPIPermission])
def department_detail(request, pk):

    department = get_object_or_404(Department, pk=pk)

    if request.method == 'GET':
        serializer = DepartmentSerializer(department)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'PUT':
        serializer = DepartmentSerializer(
            department,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    department.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

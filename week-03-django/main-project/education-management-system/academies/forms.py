from django import forms
from .models import Department, Employee, Assignment


class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department
        fields = ['name', 'description', 'logo']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Computer Science'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Brief overview of the department...'
            }),
            'logo': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }


class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee
        fields = [
            'name',
            'email',
            'designation',
            'salary',
            'department',
            'joined_at',
        ]

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'designation': forms.TextInput(attrs={'class': 'form-control'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control'}),
            'department': forms.Select(attrs={'class': 'form-select'}),
            'joined_at': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
        }


class AssignmentForm(forms.ModelForm):

    class Meta:
        model = Assignment
        fields = ['title', 'description', 'assigned_employees']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Website Audit'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe the assignment and its objectives...'
            }),
            'assigned_employees': forms.SelectMultiple(attrs={
                'class': 'form-select',
                'size': 6
            }),
        }

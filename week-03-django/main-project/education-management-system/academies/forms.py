from django import forms
from .models import Department, Employee


class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department
        fields = ['name', 'description']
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
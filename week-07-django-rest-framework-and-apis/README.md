# Week 07 — Django REST Framework & APIs

## Overview

This week focused on building RESTful APIs using **Django REST Framework (DRF)** and integrating API functionality into the existing Education Management System.

## Topics Covered

- REST API fundamentals
- HTTP methods: GET, POST, PUT and DELETE
- JSON request and response formats
- HTTP status codes
- Django REST Framework installation and configuration
- Model serializers and data validation
- API views and URL routing
- Authentication and permission-based authorization
- CRUD operations through API endpoints
- Testing APIs using the DRF Browsable API

## Practical Implementation

### Project: Education Management System API

Integrated REST API functionality into the existing Django project.

**Implemented features:**

- Department API with CRUD operations.
- Employee API with CRUD operations.
- Model serializers for Department and Employee.
- Input validation for names and employee salary.
- Permission-based access to API operations.
- Appropriate HTTP responses and error handling.
- Department relationships handled through model IDs.

### API Endpoints

| Method | Endpoint | Function |
|---|---|---|
| GET | `/api/departments/` | List departments |
| POST | `/api/departments/` | Create department |
| GET | `/api/departments/1/` | Retrieve department |
| PUT | `/api/departments/1/` | Update department |
| DELETE | `/api/departments/1/` | Delete department |
| GET | `/api/employees/` | List employees |
| POST | `/api/employees/` | Create employee |
| GET | `/api/employees/1/` | Retrieve employee |
| PUT | `/api/employees/1/` | Update employee |
| DELETE | `/api/employees/1/` | Delete employee |

*Replace `1` with an existing database record ID.*

## Testing Results

| Operation | Expected HTTP Status | Result |
|---|---:|---|
| Create Employee | 201 Created | Passed |
| Update Employee | 200 OK | Passed |
| Delete Test Employee | 204 No Content | Passed |
| Retrieve Employee | 200 OK | Tested |

## Technologies Used

- Python
- Django
- Django REST Framework
- MySQL
- JSON
- Git and GitHub

## Project Structure

```text
week-07-django-rest-framework-and-apis/
└── README.md

week-03-django/
└── main-project/
    └── education-management-system/
        ├── api/
        │   ├── serializers.py
        │   ├── views.py
        │   └── urls.py
        ├── academies/
        ├── config/
        ├── requirements.txt
        └── manage.py
```

## Key Learning Outcome

Built and integrated secured REST API endpoints into an existing Django application, enabling structured data exchange and CRUD operations through HTTP requests.
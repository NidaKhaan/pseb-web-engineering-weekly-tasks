# Week 05 — Authentication, Authorization & Static Files

## Overview

Week 05 focuses on Python decorators, authentication and authorization in Django, static and media files, file uploads, and fundamental web application security.

The practical work is connected to the existing **Education Management System** developed in Week 03. This week extends the same project; it does not require creating another Django project.

---

## Day 01 — Python Decorators

### 1. Authentication vs. Authorization

These are two important concepts in web application security.

- **Authentication — Who are you?** Authentication verifies a user's identity, usually through credentials such as a username and password.
- **Authorization — What can you access?** Authorization determines what an authenticated user is permitted to do.

Example role model:

| User | Permissions |
|---|---|
| Admin | Manage all employees |
| Manager | View and update assigned employees |
| Employee | View personal information |
| Guest | Access public pages only |

Authentication does not automatically give a user permission to access every resource.

### 2. Python Decorators

A decorator is a function that extends or modifies another function's behaviour without directly changing its original code.

Common uses include:
- Authentication and authorization checks
- Logging
- Performance monitoring
- Input validation
- Caching

Basic syntax:

```python
@decorator_name
def my_function():
    pass
```

The `@` symbol applies the decorator to the function.

#### Logging decorator example

```python
from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function is starting")
        result = func(*args, **kwargs)
        print("Function has finished")
        return result
    return wrapper

@log_call
def greet(name):
    print("Hello,", name)

greet("Ali")
```

Output:

```text
Function is starting
Hello, Ali
Function has finished
```

How it works:
1. Python defines `log_call`.
2. The decorator receives `greet` as its argument.
3. The decorator returns the `wrapper` function.
4. Calling `greet("Ali")` executes the wrapper.
5. The wrapper executes the original function and returns its result.

#### Understanding `*args` and `**kwargs`

| Syntax | Purpose |
|---|---|
| `*args` | Accepts positional arguments |
| `**kwargs` | Accepts keyword arguments |
| `func(*args, **kwargs)` | Passes arguments to the original function |
| `return wrapper` | Returns the decorated function |
| `@wraps(func)` | Preserves metadata such as the original function name and docstring |

### 3. Abstract Methods

An abstract method defines behaviour that subclasses must implement before they can be instantiated as concrete classes. Python provides the `abc` module.

```python
from abc import ABC, abstractmethod

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self):
        pass

class Developer(Employee):
    def calculate_salary(self):
        return 50000

dev = Developer()
print(dev.calculate_salary())
```

Output:

```text
50000
```

Abstract methods establish a common interface for related classes. For example, every employee type may need a salary calculation method, even when each type calculates salary differently.

### 4. Static Methods

A static method belongs to a class's namespace but does not automatically receive `self` or `cls`.

```python
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 20))
```

Output:

```text
30
```

#### Decorator comparison

| Decorator | Purpose |
|---|---|
| `@staticmethod` | Defines a method without automatic instance or class arguments |
| `@abstractmethod` | Marks a method as abstract |
| `@login_required` | Restricts Django views to authenticated users |
| `@wraps` | Preserves metadata when writing decorators |

---

## Day 02 — Django Authentication System

### 1. How Django Authentication Works

A typical protected-page workflow is:

**Browser → Request → Authentication → Authorization → View → Response**

1. The browser requests a protected page.
2. The browser sends an HTTP request to Django.
3. Django checks whether the user is logged in.
4. The application checks whether the user has permission to access the resource.
5. If access is allowed, Django executes the corresponding view.
6. Django returns a response, such as HTML, JSON, a redirect, or an error.

Not every request requires authentication or authorization. These checks depend on the application's configuration.

### 2. Django Authentication Settings

The following settings can be configured in `settings.py`:

```python
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "dashboard"
LOGOUT_REDIRECT_URL = "login"
```

- `LOGIN_URL`: destination for users who need to log in before accessing a protected view.
- `LOGIN_REDIRECT_URL`: default destination after successful login when no more specific destination is supplied.
- `LOGOUT_REDIRECT_URL`: default destination after logout.

The names `login` and `dashboard` must match named URL patterns in the project.

### 3. Creating Authentication Routes

Django provides built-in authentication views.

```python
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path(
        "login/",
        LoginView.as_view(template_name="login.html"),
        name="login"
    ),
    path(
        "logout/",
        LogoutView.as_view(),
        name="logout"
    ),
]
```

A simple login template:

```html
<h2>Login</h2>

<form method="POST">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Login</button>
</form>
```

### 4. Protecting a Dashboard

```python
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def dashboard(request):
    return render(request, "dashboard.html")
```

- If the user is authenticated, the dashboard opens.
- If the user is not authenticated, Django redirects the user to the configured login URL.

### 5. Logout Button

Use a POST form with a CSRF token:

```html
<form method="POST" action="{% url 'logout' %}">
    {% csrf_token %}
    <button type="submit">Logout</button>
</form>
```

### 6. Department and Employee Management

A Department and Employee model can represent a one-to-many relationship: one department can have multiple employees.

Example:

```python
from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Employee(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name
```

Example relationship:

- IT Department: Ali, Sara, Ahmed
- HR Department: Fatima, Zain

### 7. Practical Implementation in the Education Management System

The Week 05 authentication and authorization practical is implemented in the existing project:

`week-03-django/main-project/education-management-system/`

The project uses Django authentication and permission-based access for two manager roles:

| Role | Access |
|---|---|
| Super Admin | Full administrative access |
| Department Manager | Department section and its permitted operations |
| Employee Manager | Employee section and its permitted operations |

The implementation uses Django Groups and model permissions. Protected views check login status and the relevant model permission. Navigation links are displayed according to the user's permissions.

This is role-based access to the relevant sections. It should not be described as individual record-level assignment unless separate per-manager data filtering has also been implemented.

### 8. Additional Security and Research Topics

#### SOLID Principles

SOLID is a set of five object-oriented design principles intended to make software easier to maintain and extend:

- **S — Single Responsibility Principle:** A class should have one main responsibility.
- **O — Open/Closed Principle:** Software entities should be open for extension but closed for modification.
- **L — Liskov Substitution Principle:** Subtypes should be usable wherever their base types are expected.
- **I — Interface Segregation Principle:** Prefer small, specific interfaces over large interfaces that force unused methods.
- **D — Dependency Inversion Principle:** High-level modules should depend on abstractions rather than concrete low-level implementations.

#### SQL Injection

SQL injection occurs when untrusted input is used unsafely in database queries.

Use Django ORM queries with properly separated parameters:

```python
Employee.objects.filter(name=user_input)
```

Avoid constructing raw SQL by concatenating user input.

#### Cross-Site Scripting (XSS)

XSS occurs when untrusted content is interpreted as executable code in a user's browser. Django templates escape ordinary variable output by default:

```html
<p>{{ employee.name }}</p>
```

Avoid marking untrusted user content as safe.

#### Cross-Site Request Forgery (CSRF)

CSRF attacks attempt to cause a user's browser to submit unwanted authenticated requests. Include Django's CSRF token in applicable POST forms:

```html
<form method="POST">
    {% csrf_token %}
    <button type="submit">Save</button>
</form>
```

#### Blob Storage

Blob stands for Binary Large Object. Blob storage systems are designed for unstructured data, including images, videos, audio, documents, and backups.

A common application workflow is:

**Image uploaded → Storage system → File reference saved in database → Image displayed on website**

An application might use local media storage during development and cloud object storage in production.

#### Python Libraries

A Python library provides reusable code that developers can import into their programs.

| Library | Main purpose |
|---|---|
| NumPy | Numerical computing |
| Pandas | Data manipulation |
| Matplotlib | Data visualization |
| Requests | HTTP requests |
| Pillow | Image processing |
| Django | Web application development |
| scikit-learn | Machine learning |

Libraries help developers avoid repetitive code, reuse existing functionality, and work with established tools.

#### ManyToManyField

Django's `ManyToManyField` models a relationship in which multiple records on one side can be associated with multiple records on the other side.

---

## Day 03 — Django Static Files & Media Files

### 1. Static Files

Static files are assets used by a web application, such as:
- CSS stylesheets
- JavaScript files
- Website logos and icons
- Background images

Example structure:

```text
myproject/
├── manage.py
├── myapp/
│   ├── models.py
│   ├── views.py
│   └── static/
│       └── myapp/
│           ├── css/
│           │   └── style.css
│           ├── js/
│           │   └── script.js
│           └── images/
│               └── logo.png
└── myproject/
    └── settings.py
```

### 2. Configure Static Files

In `settings.py`:

```python
STATIC_URL = "static/"
```

In a template:

```html
{% load static %}

<link rel="stylesheet" href="{% static 'myapp/css/style.css' %}">

<img src="{% static 'myapp/images/logo.png' %}" alt="Website Logo">
```

### 3. Static Files vs. Media Files

| Static Files | Media Files |
|---|---|
| Usually provided by developers | Usually uploaded by users |
| CSS, JavaScript, icons | Profile pictures, uploaded logos |
| Managed using Django static files | Managed using Django file storage |
| Referenced with `{% static %}` | Referenced through file fields |

A default company logo is usually a static file. A department logo uploaded through a form is usually a media file.

### 4. Upload Department Logos

The notes describe adding department-logo upload functionality.

#### Step 1 — Install Pillow

```bash
pip install Pillow
```

#### Step 2 — Update the Department Model

```python
from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(
        upload_to="department_logos/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name
```

- `ImageField` stores a reference to the uploaded image.
- `upload_to` specifies the directory within the configured storage.
- `blank=True` allows the form field to be empty.
- `null=True` allows a database NULL value.

#### Step 3 — Configure Media Settings

In `settings.py`:

```python
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
```

#### Step 4 — Configure Development URLs

In the project's main `urls.py`:

```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Existing URL patterns
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
```

This is a development configuration, not a production media-serving solution.

#### Step 5 — Create a ModelForm

```python
from django import forms
from .models import Department

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ["name", "logo"]
```

#### Step 6 — Create the Upload View

```python
from django.shortcuts import render, redirect
from .forms import DepartmentForm

def create_department(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("department_list")
    else:
        form = DepartmentForm()

    return render(
        request,
        "department_form.html",
        {"form": form}
    )
```

This example assumes a URL named `department_list` exists. Access controls should also be applied before using an upload view in an employee management application.

#### Step 7 — Create the Upload Template

```html
<h2>Create Department</h2>

<form method="POST" enctype="multipart/form-data">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Save Department</button>
</form>
```

`enctype="multipart/form-data"` is required for this type of file upload.

#### Step 8 — Display the Department Logo

```html
<h2>{{ department.name }}</h2>

{% if department.logo %}
    <img
        src="{{ department.logo.url }}"
        alt="{{ department.name }} Logo"
        width="150"
    >
{% endif %}
```

### 5. Additional Security Risks

- **SQL Injection:** Use Django ORM queries and avoid unsafe SQL string concatenation.
- **XSS:** Rely on normal template escaping and do not mark untrusted content as safe.
- **CSRF:** Include CSRF tokens in applicable POST forms.
- **Database security:** Protect database credentials, restrict access, and use safe query practices.

---

## Week 05 — Assignments & Action Items

### Day 01 — Decorators
- [ ] Understand Python decorators.
- [ ] Implement a logging decorator.
- [ ] Practice `*args` and `**kwargs`.
- [ ] Understand abstract methods.
- [ ] Understand static methods.
- [ ] Study authentication versus authorization.

### Day 02 — Authentication
- [ ] Implement Django login.
- [ ] Implement Django logout.
- [ ] Configure authentication settings.
- [ ] Protect dashboard views.
- [ ] Create a Department Manager.
- [ ] Create an Employee Manager.
- [ ] Research SOLID principles.
- [ ] Study SQL injection, XSS, and CSRF.
- [ ] Research blob storage.
- [ ] Research Python libraries.

### Day 03 — Static Files
- [ ] Configure Django static files.
- [ ] Connect CSS and JavaScript.
- [ ] Display website logos.
- [ ] Add department-logo upload functionality.
- [ ] Save uploaded image references.
- [ ] Display department logos.
- [ ] Practice Django forms.
- [ ] Create an assignment-related model.

### Additional notebook references
- Inventory Audit — Ali
- Website Audit — Sara
- Another website audit entry with an unclear assignee.
- Django `ManyToManyField` for many-to-many relationships.

---

## Quick Revision

| Concept | Key idea |
|---|---|
| Authentication | Verifies identity |
| Authorization | Checks permissions |
| Decorator | Extends function behaviour |
| Abstract method | Defines a required subclass interface |
| Static method | Does not receive automatic `self` or `cls` |
| Django `LoginView` | Provides built-in login functionality |
| Django `LogoutView` | Provides built-in logout functionality |
| `login_required` | Protects views |
| `STATIC_URL` | Defines the URL prefix for static assets |
| `MEDIA_ROOT` | Defines the local media storage directory |
| `ImageField` | Stores a file reference for an image |
| `request.FILES` | Contains uploaded files |
| SQL injection | Database query injection vulnerability |
| XSS | Browser script injection vulnerability |
| CSRF | Forged authenticated request vulnerability |
| Blob storage | Storage for unstructured data |
| `ManyToManyField` | Models many-to-many relationships |

## Final Learning Outcome

By the end of Week 05, the goal is to understand how to build a Django application that authenticates users, restricts access to protected pages, manages departments and employees, handles static and uploaded media files, and applies fundamental web security practices.



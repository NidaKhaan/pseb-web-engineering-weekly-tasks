# Week 03 — Lecture 03: Django URLs, Views, Templates and Admin

## 1. HTTP and HTTPS

### HTTP

HTTP stands for HyperText Transfer Protocol.

It is a communication protocol used for transferring information between a client (such as a web browser) and a web server.

### HTTPS

HTTPS stands for HyperText Transfer Protocol Secure.

It provides secure communication between the browser and server through encryption using TLS.

### HTTP vs HTTPS

| HTTP | HTTPS |
|---|---|
| Communication is not encrypted by HTTP itself | Communication is encrypted using TLS |
| Data can be exposed if intercepted | Helps protect data during transmission |
| Uses `http://` | Uses `https://` |

### Request–Response Cycle

The request–response cycle describes how a browser communicates with a web server.

1. A user enters a URL or performs an action.
2. The browser sends an HTTP request.
3. The server processes the request.
4. The server sends an HTTP response.
5. The browser displays the response.

Example:

A user opens a department page. The browser requests the page, Django processes it and returns the HTML response.

## 2. GET and POST Methods

HTTP methods describe the type of operation a client wants to perform.

### GET Method

GET is commonly used to retrieve information from a server.

Characteristics:
- Used for read operations.
- Parameters may be included in the URL.
- Can be bookmarked.
- Should not be used to perform operations that change server data.

Example:

```http
GET /departments/
```

A Django view can access GET parameters through:

```python
request.GET
```

Example:

```python
search = request.GET.get('search')
```

### POST Method

POST is commonly used to submit data to a server.

It is frequently used for:
- Creating records.
- Submitting forms.
- Updating records.
- Other operations that change server-side data.

Example:

```http
POST /departments/add/
```

A Django view accesses submitted form data through:

```python
request.POST
```

### GET vs POST

| GET | POST |
|---|---|
| Retrieves data | Submits data |
| Parameters commonly appear in URL | Data is commonly sent in request body |
| Used for read operations | Commonly used for form submissions and changes |
| Can be bookmarked | Form submissions are generally not bookmarked as a reusable request |

**Important:** POST does not automatically make data secure. Use HTTPS and Django's CSRF protection for appropriate security.

## 3. URL Fundamentals

A URL stands for Uniform Resource Locator.

It identifies the location of a resource on the web.

Example:

```text
http://localhost:8000/departments/
```

Components:

- `http` — protocol.
- `localhost` — host.
- `8000` — port.
- `/departments/` — path.

### URL Routing

URL routing is the process of directing incoming requests to the appropriate application view.

Example:

```text
/departments/  → departments view
/employees/    → employees view
```

### URL Registration

URL registration connects URL patterns with views in Django.

Django uses `urls.py` to define URL patterns.

## 4. Django URL Configuration

### path()

The `path()` function is used to define URL patterns.

### urlpatterns

`urlpatterns` is a list containing the URL patterns recognized by Django.

Example:

```python
from django.urls import path
from . import views

urlpatterns = [
    path('departments/', views.departments, name='departments'),
    path('employees/', views.employees, name='employees'),
]
```

Explanation:

- `path()` defines a URL pattern.
- The first argument is the URL path.
- The second argument identifies the view.
- `name` provides a reusable name for the URL.

### URL Dispatcher

Django's URL dispatcher checks incoming URL paths and routes matching requests to their corresponding views.

## 5. Django Views

A view handles an incoming request and returns a response.

Views contain the logic used to process requests and provide information to the browser.

### Function-Based Views

A function-based view is a Python function that accepts a request object and returns a response.

Example:

```python
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Education Management System")
```

### Request Object

The request object contains information about the incoming HTTP request.

Common properties:

- `request.method`
- `request.GET`
- `request.POST`
- `request.user`

### Response Handling

A view can return:
- An HTTP response.
- An HTML template.
- A redirect.
- Other supported response types.

Example:

```python
from django.http import HttpResponse

def departments(request):
    return HttpResponse("Departments Page")
```

## 6. Django Templates

Templates are used to create the HTML pages displayed to users.

They separate the presentation layer from the application's Python logic.

### Templates Folder

A project can use a central templates folder.

Example:

```text
project/
├── manage.py
├── config/
└── templates/
    ├── departments.html
    └── employees.html
```

Django must be configured to locate the templates folder through `settings.py`.

Example configuration:

```python
'DIRS': [BASE_DIR / 'templates'],
```

### Dynamic Pages

A dynamic page displays information that can change depending on database records or information passed from a view.

Example:

A department page can display the current departments stored in the database.

## 7. Django Template Language (DTL)

Django Template Language allows dynamic data and template logic to be used inside HTML templates.

### Template Variables

Variables display values passed from a Django view.

Syntax:

```django
{{ page }}
```

Example:

```html
<h1>{{ page }}</h1>
```

### Template Tags

Template tags provide functionality such as loops and conditions.

Example using a loop:

```django
{% for item in list %}
    <p>{{ item }}</p>
{% endfor %}
```

Explanation:

- `{% for %}` starts the loop.
- `{{ item }}` displays the current item.
- `{% endfor %}` ends the loop.

### Dynamic Content

Dynamic content is generated using values passed from the view.

Example:

A view sends a list of departments, and the template displays each department using a loop.

## 8. render() Function

Django's `render()` function combines a template with context data and returns an HTTP response.

Example:

```python
from django.shortcuts import render

def departments(request):
    return render(request, 'departments.html')
```

### Sending Data to Templates

The `render()` function accepts:
- The request object.
- The template name.
- An optional context dictionary.

Example:

```python
def departments(request):
    data = {
        'page': 'Departments',
    }

    return render(request, 'departments.html', data)
```

## 9. Context Dictionary

A context dictionary sends data from a Django view to an HTML template.

Example:

```python
def departments(request):
    departments = ['IT', 'HR', 'Accounts']

    data = {
        'list': departments,
        'page': 'Department',
    }

    return render(request, 'departments.html', data)
```

The template:

```html
<h1>{{ page }}</h1>

{% for item in list %}
    <p>{{ item }}</p>
{% endfor %}
```

The view provides the data, and the template displays it.

## 10. Django ORM and Database Integration

Django ORM allows applications to interact with database records using Python objects and model methods.

Example:

```python
Department.objects.all()
```

This retrieves all department records.

Other useful ORM operations:

```python
Department.objects.create(title="IT")
```

```python
Department.objects.filter(title="IT")
```

```python
Department.objects.get(id=1)
```

### Automatic Updates

When a record is created or updated through Django ORM, Django saves the change to the configured database.

For example:

```python
Department.objects.create(title="Accounts")
```

The record is stored in the database without manually writing an SQL INSERT query.

## 11. MVC and MVT Architecture

### MVC

MVC stands for Model–View–Controller.

It is a software architectural pattern that separates:
- Model: data and database-related logic.
- View: presentation.
- Controller: handles application input and coordinates operations.

### Django MVT

Django uses an architecture commonly described as Model–View–Template (MVT).

| Component | Responsibility |
|---|---|
| Model | Defines data structure and database interaction |
| View | Handles requests and application logic |
| Template | Controls the presentation of information |
| URLs | Routes requests to views |

Example request flow:

```text
Browser
   ↓
URL Configuration
   ↓
View
   ↓
Model / Database
   ↓
View
   ↓
Template
   ↓
HTTP Response
   ↓
Browser
```

## 12. Static Files and CSS

Static files are files used by a website that are not generated dynamically for each request.

Examples:
- CSS files.
- JavaScript files.
- Images.
- Icons.

### Static Folder

A Django application can store static files inside a `static` directory.

Example:

```text
myapp/
├── static/
│   └── myapp/
│       └── style.css
├── templates/
└── views.py
```

### Linking CSS Files

First load the static template tag:

```django
{% load static %}
```

Then link the CSS file:

```html
<link rel="stylesheet" href="{% static 'myapp/style.css' %}">
```

Example CSS:

```css
body {
    font-family: Arial, sans-serif;
    background-color: #f4f6f9;
    margin: 0;
}

h1 {
    color: #243b53;
}
```

CSS controls the appearance and layout of the webpage.

## 13. Port Concept

A port is a communication endpoint used by applications and services on a computer.

A port helps the operating system direct network traffic to the appropriate service.

Example:

```text
http://localhost:8000/
```

- `localhost` refers to the local computer.
- `8000` is the port used by Django's development server by default.

The port can be changed when starting the development server.

Example:

```bash
python manage.py runserver 8080
```

## 14. First Django Web Application

The instructor's material includes an Employee View and Department View.

These views display database records on webpages.

Example:

```python
def departments(request):
    departments = Department.objects.all()

    return render(
        request,
        'departments.html',
        {'list': departments}
    )
```

The corresponding template:

```html
<h1>Departments</h1>

{% for department in list %}
    <p>{{ department.title }}</p>
{% endfor %}
```

The database records are retrieved through ORM and displayed dynamically.

## 15. Django Administration

Django provides a built-in administration interface for managing application data.

It allows authorized administrators to manage database records through a browser.

### admin.py

Models must be registered to make them available in Django Admin.

Example:

```python
from django.contrib import admin
from .models import Department, Employee

admin.site.register(Department)
admin.site.register(Employee)
```

### Superuser Creation

A superuser is an account with administrative privileges.

Create one using:

```bash
python manage.py createsuperuser
```

Django asks for:
- Username.
- Email address.
- Password.

### Running the Development Server

Use:

```bash
python manage.py runserver
```

Default development URL:

```text
http://localhost:8000/
```

Admin panel:

```text
http://localhost:8000/admin/
```

The superuser credentials can be used to access the admin panel.

## 16. Security Concepts

The instructor's document also mentions social engineering and phishing.

### Social Engineering

Social engineering involves manipulating people into revealing confidential information or performing actions that compromise security.

### Phishing

Phishing is a type of social engineering attack in which an attacker attempts to trick users through fraudulent messages, links or websites.

Examples:
- Fake login pages.
- Fake links.
- Fraudulent websites.
- Attempts to steal credentials.

### Fake Links and Websites

Attackers may create websites that imitate legitimate services to trick users into entering personal information.

### Credential Theft

Credential theft involves obtaining usernames, passwords or other authentication information without authorization.

**Security reminder:** Never enter credentials on suspicious links or websites. Verify website addresses and use HTTPS.

## 17. Quick Revision

| Topic | Key idea |
|---|---|
| HTTP | Web communication protocol |
| HTTPS | HTTP communication protected using TLS |
| GET | Commonly retrieves data |
| POST | Commonly submits data |
| URL | Address of a web resource |
| path() | Defines URL patterns |
| urlpatterns | Stores URL patterns |
| View | Handles requests and generates responses |
| Template | HTML presentation layer |
| DTL | Adds dynamic data and template logic |
| render() | Renders a template with context |
| Context Dictionary | Sends data to templates |
| ORM | Interacts with database through objects |
| MVT | Model, View and Template architecture |
| Static Files | CSS, JavaScript and images |
| Port | Network communication endpoint |
| admin.py | Registers models for administration |
| createsuperuser | Creates an administrator account |
| runserver | Starts Django's development server |
| Social Engineering | Manipulation-based attacks |
| Phishing | Fraudulent attempts to obtain information |

## 18. Learning Checklist

- [ ] Understand HTTP and HTTPS.
- [ ] Understand GET and POST.
- [ ] Understand URL structure and routing.
- [ ] Practise URL registration using `path()`.
- [ ] Create function-based views.
- [ ] Understand request and response handling.
- [ ] Create a templates folder.
- [ ] Practise Django Template Language.
- [ ] Use `render()` and context dictionaries.
- [ ] Retrieve database records through ORM.
- [ ] Understand MVT architecture.
- [ ] Create a static folder and apply CSS.
- [ ] Understand localhost and ports.
- [ ] Register models in Django Admin.
- [ ] Create a superuser.
- [ ] Run the Django development server.
- [ ] Understand phishing and social engineering.

---


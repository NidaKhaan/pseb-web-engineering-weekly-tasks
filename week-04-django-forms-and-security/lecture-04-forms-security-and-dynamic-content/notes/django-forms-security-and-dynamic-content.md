# Django Forms, Security and Dynamic Web Development

**Program:** PSEB Web Engineering Bootcamp  
**Week:** 04  
**Lecture:** 04  
**Subject:** Django Web Development

---

## 1. HTML Forms

HTML forms allow users to submit information to a web application.

Common uses include:

- Login and registration
- Data entry
- Search functionality
- Updating records
- Submitting feedback

### Basic HTML Form

```html
<form method="POST" action="/submit/">
    <input type="text" name="username" placeholder="Enter username">
    <button type="submit">Submit</button>
</form>
```

Important attributes:

| Attribute | Purpose |
|---|---|
| `action` | Specifies where form data is submitted |
| `method` | Specifies how data is transmitted |
| `name` | Identifies the submitted field |
| `type` | Defines the input type |

## 2. GET and POST Requests

HTTP methods define how a client communicates with a server.

### GET Request

GET is generally used to retrieve information.

Characteristics:
- Data may appear in the URL as query parameters.
- Useful for search and filtering.
- Can be bookmarked.
- Should not be used for sensitive information or state-changing operations.

Example:

```text
http://localhost:8000/search/?name=Ali
```

### POST Request

POST is generally used to submit data to the server.

Common uses:
- Creating records
- Updating records
- Deleting records
- Login and registration forms

Characteristics:
- Data is sent in the request body.
- Data is not normally displayed in the URL.
- Supports larger request payloads than typical URL query strings.
- Does not automatically encrypt data; HTTPS is still necessary.

### GET vs POST

| GET | POST |
|---|---|
| Retrieves information | Submits information |
| Parameters commonly appear in URL | Data is sent in request body |
| Suitable for search | Suitable for form submissions |
| Should not change server state | Often used for state-changing operations |

## 3. CSRF Protection

CSRF stands for **Cross-Site Request Forgery**.

It is an attack in which an attacker attempts to trick an authenticated user's browser into submitting an unwanted request to a website.

Django provides built-in CSRF protection.

### Django CSRF Token

In a Django POST form:

```html
<form method="POST">
    {% csrf_token %}

    <input type="text" name="username">

    <button type="submit">Submit</button>
</form>
```

The `{% csrf_token %}` template tag adds a security token that Django validates when processing the request.

**Important:** CSRF protection does not replace authentication, authorization or HTTPS.

## 4. Middleware in Django

Middleware is a component that processes requests and responses globally.

It operates between the web server and Django's view handling.

### Request–Response Flow

```mermaid
flowchart TD
    A[Browser Request] --> B[Django Middleware]
    B --> C[URL Dispatcher]
    C --> D[View Function]
    D --> E[Database / ORM]
    E --> D
    D --> F[Middleware Response Processing]
    F --> G[Browser Response]
```

Middleware can support:

- Security checks
- Authentication
- Session management
- CSRF protection
- Request and response processing

Django includes built-in middleware configured through `MIDDLEWARE` in `settings.py`.

## 5. Web Application Security

Security is essential when developing web applications that process user information.

### 5.1 Phishing

Phishing is a social engineering technique in which attackers use deceptive messages or websites to steal information.

Examples:
- Fake login pages
- Suspicious links
- Fraudulent emails
- Impersonation of trusted services

Prevention:
- Verify website URLs.
- Avoid suspicious links.
- Never share credentials through untrusted pages.
- Use multi-factor authentication where available.

### 5.2 Cross-Site Scripting (XSS)

XSS stands for **Cross-Site Scripting**.

It occurs when an attacker injects malicious scripts into content that is displayed to other users.

Prevention:
- Escape untrusted output.
- Validate input where appropriate.
- Avoid unsafe HTML rendering.
- Use Django's template autoescaping.
- Apply additional security controls where necessary.

### 5.3 SQL Injection

SQL injection occurs when untrusted input is improperly incorporated into SQL queries.

Example of unsafe query construction:

```python
query = "SELECT * FROM users WHERE name = '" + username + "'"
```

This approach can allow malicious input to alter the intended SQL query.

Safer approaches include:
- Django ORM
- Parameterized SQL queries
- Input validation
- Appropriate database permissions

Example using Django ORM:

```python
employees = Employee.objects.filter(name=username)
```

The ORM handles query parameterization rather than directly inserting user input into SQL syntax.

## 6. Encryption and Decryption

### Encryption

Encryption transforms readable information (plaintext) into an encoded form (ciphertext) using a cryptographic key.

### Decryption

Decryption converts ciphertext back into readable information using the appropriate key.

```text
Plaintext
    |
    v
Encryption + Key
    |
    v
Ciphertext
    |
    v
Decryption + Key
    |
    v
Original Plaintext
```

Encryption helps protect sensitive information during storage and transmission.

HTTPS uses TLS to protect data exchanged between a browser and a server.

**Important distinction:** Passwords should normally be stored using secure password hashing, not reversible encryption. Django provides password hashing utilities.

## 7. Static and Dynamic Content

### Static Content

Static content remains the same until the underlying file or content is changed.

Examples:
- Logos
- Images
- CSS files
- Fixed HTML pages

### Dynamic Content

Dynamic content is generated or updated based on data, user requests or application logic.

Examples:
- Employee records
- Department lists
- User profiles
- Dashboard statistics

| Static Content | Dynamic Content |
|---|---|
| Fixed content | Data-driven content |
| Usually served as files | Generated through application logic |
| Example: logo | Example: employee count |

## 8. Django Models and Forms

Django models define the structure of database records.

Django forms handle user input, validation and data processing.

### Model Example

```python
from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
```

### ModelForm Example

```python
from django import forms
from .models import Department

class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department
        fields = ["name", "description"]
```

A ModelForm automatically creates form fields based on the specified model fields and provides validation.

## 9. Form Validation

Form validation ensures that submitted information meets the application's requirements.

Examples:
- Required fields
- Correct email format
- Maximum field length
- Valid numeric values
- Business-specific rules

Example:

```python
if form.is_valid():
    form.save()
```

Django validates the form before saving its data.

## 10. Bootstrap Framework

Bootstrap is a frontend framework used to build responsive and consistent user interfaces.

### Common Features

- Responsive grid system
- Navigation bars
- Buttons
- Cards
- Tables
- Forms
- Alerts
- Modals

### Example Bootstrap Button

```html
<button class="btn btn-primary">
    Save
</button>
```

### Example Bootstrap Card

```html
<div class="card">
    <div class="card-body">
        <h5 class="card-title">Employees</h5>
        <p class="card-text">Manage employee records.</p>
    </div>
</div>
```

Bootstrap can be included through a CDN or installed locally.

## 11. Django Views and Dynamic Content

Django views process requests and return responses.

They can retrieve database information and pass it to templates through a context dictionary.

### Example View

```python
from django.shortcuts import render
from .models import Employee

def employee_list(request):
    employees = Employee.objects.all()

    context = {
        "employees": employees
    }

    return render(
        request,
        "employee_list.html",
        context
    )
```

### Displaying Data in a Template

```html
<h2>Employee List</h2>

{% for employee in employees %}
    <p>{{ employee.name }}</p>
{% empty %}
    <p>No employees found.</p>
{% endfor %}
```

The template displays database records dynamically.

## 12. Template Inheritance

Template inheritance allows multiple pages to reuse a common layout.

A base template usually contains:
- Navigation bar
- Header
- Footer
- Shared CSS and JavaScript references
- Content blocks

### Base Template

```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}My Application{% endblock %}</title>
</head>
<body>

    <nav>
        <h2>Education Management System</h2>
    </nav>

    {% block content %}
    {% endblock %}

</body>
</html>
```

### Child Template

```html
{% extends "base.html" %}

{% block title %}
    Employee List
{% endblock %}

{% block content %}
    <h1>Employees</h1>
{% endblock %}
```

This reduces repeated code and makes application maintenance easier.

## 13. Dashboard Development

A dashboard presents important application information in one place.

Common components:
- Statistics cards
- Navigation bar
- Recent records
- Tables
- Charts
- Quick actions

### Dynamic Dashboard Statistics

```python
employee_count = Employee.objects.count()
department_count = Department.objects.count()
```

These values can be passed to a template and displayed in Bootstrap cards.

Example:

```html
<div class="card">
    <div class="card-body">
        <h5>Total Employees</h5>
        <h2>{{ employee_count }}</h2>
    </div>
</div>
```

The counts are retrieved from the database instead of being hardcoded.

## 14. Practical Application

The Education Management System developed during the bootcamp demonstrates these concepts through:

| Concept | Application |
|---|---|
| Django Forms | Department and employee forms |
| POST Requests | Submitting records |
| CSRF Protection | Secure form submissions |
| ModelForms | Model-based data entry |
| Validation | Checking submitted information |
| ORM | Retrieving and managing records |
| Dynamic Content | Displaying database records |
| Bootstrap | Responsive interface |
| Dashboard | Employee and department statistics |
| Templates | Shared page layouts |

The practical project connects the theoretical concepts of this lecture to an actual Django application.

## 15. Quick Revision

| Term | Meaning |
|---|---|
| GET | Request used to retrieve information |
| POST | Request used to submit information |
| CSRF | Cross-Site Request Forgery |
| Middleware | Request and response processing layer |
| XSS | Cross-Site Scripting |
| SQL Injection | Attack involving unsafe SQL construction |
| ORM | Object Relational Mapping |
| ModelForm | Django form based on a model |
| Validation | Checking whether submitted data is valid |
| Bootstrap | Responsive frontend framework |
| Dynamic Content | Content generated from changing data |
| Template Inheritance | Reusing a common template layout |

## Key Takeaways

- HTML forms collect user input.
- GET and POST serve different purposes.
- Django provides built-in CSRF protection.
- Middleware processes requests and responses.
- Secure applications must protect against common web vulnerabilities.
- Django Forms simplify input validation.
- Bootstrap helps create responsive interfaces.
- Django templates display dynamic information.
- ORM allows applications to interact with databases.
- Dashboards can present real-time database statistics.

---

**End of Lecture 04 Notes**
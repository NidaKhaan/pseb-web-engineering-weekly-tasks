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

## 4. Dynamic Routing in Django

Dynamic routing allows URLs to contain variable values that are passed to Django views.

It is useful when displaying, editing or deleting specific database records.

### Example URL Configuration

```python
from django.urls import path
from . import views

urlpatterns = [
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/<int:pk>/', views.employee_detail, name='employee_detail'),
    path('employees/<int:pk>/edit/', views.employee_edit, name='employee_edit'),
]
```

### Explanation

- `employees/` displays the employee list.
- `<int:pk>` captures an integer from the URL.
- `pk` represents the primary key of a database record.
- Django passes the captured value to the corresponding view.

### Example View

```python
from django.shortcuts import render, get_object_or_404
from .models import Employee

def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    return render(
        request,
        'employee_detail.html',
        {'employee': employee}
    )
```

When a user visits `/employees/5/`, Django retrieves the employee whose primary key is 5.

### Common URL Converters

| Converter | Purpose | Example |
|---|---|---|
| `int` | Integer values | `<int:id>` |
| `str` | Non-empty strings excluding `/` | `<str:name>` |
| `slug` | Slug values | `<slug:title>` |
| `uuid` | UUID values | `<uuid:id>` |
| `path` | Strings including `/` | `<path:location>` |

**Important:** Dynamic routing identifies which resource a URL refers to. It does not automatically verify whether the user has permission to access that resource.

## 5. Middleware in Django

Middleware is a component that processes requests and responses globally.

It operates between the web server and Django's view handling.

### Request–Response Flow

```mermaid
flowchart TD
    A[Browser Request] --> B[Request Middleware]
    B --> C[URL Dispatcher]
    C --> D[View Function]
    D --> E[Database / ORM]
    E --> D
    D --> F[Response Middleware]
    F --> G[Browser Response]
```

### Middleware Responsibilities

Middleware can support:

- Security checks
- Authentication
- Session management
- CSRF protection
- Request and response processing
- Logging and monitoring

### Middleware Configuration in Django

Django includes built-in middleware configured through `MIDDLEWARE` in `settings.py`.

Example:

```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
```

### Explanation of Common Middleware

| Middleware | Purpose |
|---|---|
| SecurityMiddleware | Provides security-related protections |
| SessionMiddleware | Manages user sessions |
| CommonMiddleware | Handles common request processing |
| CsrfViewMiddleware | Provides CSRF protection |
| AuthenticationMiddleware | Associates users with requests |
| MessageMiddleware | Supports temporary messages |
| XFrameOptionsMiddleware | Helps protect against clickjacking |

Django processes middleware in the configured order for incoming requests and unwinds the middleware chain for responses.

## 6. Web Application Security

Security is essential when developing web applications that process user information.

### 6.1 Phishing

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

### 6.2 Cross-Site Scripting (XSS)

XSS stands for **Cross-Site Scripting**.

It occurs when an attacker injects malicious scripts into content that is displayed to other users.

Prevention:

- Escape untrusted output.
- Validate input where appropriate.
- Avoid unsafe HTML rendering.
- Use Django's template autoescaping.
- Apply additional security controls where necessary.

### 6.3 SQL Injection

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

### 6.4 Brute-Force Attack

A brute-force attack is an attempt to gain unauthorized access by repeatedly trying different passwords or credentials until the correct combination is found.

Example:

An attacker repeatedly attempts to log in using different password combinations.

Possible consequences:

- Unauthorized account access
- Compromised user information
- Account takeover

Prevention:

- Rate limiting
- Account lockout or temporary delays after repeated failures
- Strong passwords
- Multi-factor authentication (MFA)
- Monitoring suspicious login attempts

## 7. Encryption, Decryption and Hashing

### 7.1 Encryption

Encryption transforms readable information (plaintext) into an encoded form (ciphertext) using a cryptographic key.

### 7.2 Decryption

Decryption converts ciphertext back into readable information using the appropriate key.

### Encryption and Decryption Flow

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

### 7.3 Password Hashing

Password hashing is a security technique that converts a password into a fixed-format representation using a one-way mathematical function.

Unlike encryption, hashing is not designed to be reversed to recover the original password.

### Why Is Password Hashing Important?

If a database is compromised, securely hashed passwords are much harder to recover than plaintext passwords.

### Password Hashing Process

```text
User Password
      |
      v
Hashing Algorithm + Salt
      |
      v
Stored Password Hash
```

During login:

```text
Entered Password
      |
      v
Password Verification
      |
      v
Compare with Stored Hash
      |
      v
Authentication Result
```

A salt is additional random data used during password hashing to help prevent identical passwords from producing identical stored hashes.

### Hashing vs Encryption

| Hashing | Encryption |
|---|---|
| One-way process | Reversible with the appropriate key |
| Used for password storage | Used to protect information |
| Not designed for decryption | Supports decryption |
| Example: Argon2 | Example: AES |

### Django Password Hashing Example

Django provides built-in password hashing and verification utilities.

```python
from django.contrib.auth.hashers import make_password, check_password

password = "ExamplePassword123"

# Generate a secure password hash
hashed_password = make_password(password)

# Verify the password
result = check_password(password, hashed_password)

print(result)
```

Output:

```text
True
```

Django's authentication system handles password hashing automatically when using its user creation and password-setting methods.

**Important:** Passwords should never be stored as plain text. Secure password hashing should be used instead of reversible encryption for password storage.

## 8. Static and Dynamic Content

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

## 9. Django Models and Forms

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

## 10. Form Validation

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

## 11. Bootstrap Framework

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

### 11.1 Content Delivery Network (CDN)

A Content Delivery Network (CDN) is a distributed network of servers that delivers website resources to users from locations closer to them.

CDNs help improve website loading speed, reduce latency and distribute traffic.

Common resources delivered through CDNs:

- CSS files
- JavaScript files
- Images
- Fonts
- Videos and other static assets

### How a CDN Works

```text
        User Browser
             |
             v
        CDN Network
             |
      Nearest CDN Server
             |
             v
       Website Resources
```

### Advantages of CDN

- Faster content delivery
- Reduced latency
- Less traffic on the origin server
- Improved availability
- Better handling of high traffic

### Example: Bootstrap Through a CDN

```html
<link
    href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
    rel="stylesheet"
>
```

Instead of downloading and hosting Bootstrap CSS yourself, the browser retrieves it from the CDN.

## 12. Django Views and Dynamic Content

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

## 13. Denial of Service (DoS) and Distributed Denial of Service (DDoS)

### 13.1 Denial of Service (DoS)

A Denial of Service (DoS) attack attempts to make a website, server or application unavailable by overwhelming it with excessive requests or consuming its resources.

### Effects of DoS Attacks

- Server overload
- Slow response times
- Application downtime
- Legitimate users cannot access services

Example:

A server receives an unusually large number of requests from one attacking source and becomes unable to serve normal users.

### Prevention

- Rate limiting
- Firewalls
- Traffic monitoring
- Resource management
- Traffic filtering

### 13.2 Distributed Denial of Service (DDoS)

A Distributed Denial of Service (DDoS) attack is similar to a DoS attack, but malicious traffic comes from multiple devices or sources simultaneously.

These devices may be part of a **botnet**, which is a group of compromised devices controlled by an attacker.

### DoS vs DDoS

| DoS | DDoS |
|---|---|
| Usually originates from one source | Originates from multiple sources |
| Traffic is less distributed | Traffic is distributed across many devices |
| May be easier to identify and block | More difficult to filter and mitigate |
| Targets service availability | Targets service availability |

### Prevention and Mitigation

- DDoS protection services
- CDN-based traffic distribution and filtering
- Firewalls
- Traffic monitoring
- Rate limiting
- Network-level filtering

**Important:** A CDN can help distribute and filter traffic, but using a CDN alone does not guarantee complete protection against DDoS attacks.

## 14. Rate Limiting

Rate limiting is a technique that restricts how many requests a user, IP address or client can make within a specified period.

It helps protect applications from excessive requests, automated abuse and certain types of attacks.

### How Rate Limiting Works

```text
User Requests
      |
      v
Rate Limiting Check
      |
      v
Request Limit Exceeded?
      |
   Yes / No
    /    \
   v      v
 Block   Allow
 Request Request
```

### Example Rate Limit

```text
Maximum: 5 requests
Time Window: 1 minute

Requests 1–5: Allowed
Request 6: Temporarily rejected
```

When a request limit is exceeded, an application or API may return an HTTP `429 Too Many Requests` response.

### Benefits of Rate Limiting

- Reduces automated abuse
- Helps prevent brute-force attempts
- Protects server resources
- Controls excessive API requests
- Improves service availability

**Important:** Rate limiting alone cannot stop every DoS or DDoS attack. It is one layer of a broader security strategy.

## 15. Template Inheritance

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

## 16. Dashboard Development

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

## 17. Practical Application

The Education Management System developed during the bootcamp demonstrates these concepts through:

| Concept | Application |
|---|---|
| Django Forms | Department and employee forms |
| POST Requests | Submitting records |
| CSRF Protection | Secure form submissions |
| Dynamic Routing | Accessing specific employee or department records |
| Middleware | Request and response processing |
| ModelForms | Model-based data entry |
| Validation | Checking submitted information |
| ORM | Retrieving and managing records |
| Password Hashing | Secure user password storage |
| Dynamic Content | Displaying database records |
| Bootstrap | Responsive interface |
| CDN | Loading Bootstrap resources |
| Dashboard | Employee and department statistics |
| Templates | Shared page layouts |

The practical project connects the theoretical concepts of this lecture to an actual Django application.

## 18. Quick Revision

| Term | Meaning |
|---|---|
| GET | Request used to retrieve information |
| POST | Request used to submit information |
| CSRF | Cross-Site Request Forgery |
| Dynamic Routing | URL patterns that capture variable values |
| URL Converter | Defines the type of value captured from a URL |
| Middleware | Request and response processing layer |
| Phishing | Deceptive technique used to steal information |
| XSS | Cross-Site Scripting |
| SQL Injection | Attack involving unsafe SQL construction |
| Encryption | Reversible protection of information using a key |
| Decryption | Conversion of ciphertext back to readable information |
| Hashing | One-way transformation used for secure password storage |
| ORM | Object Relational Mapping |
| ModelForm | Django form based on a model |
| Validation | Checking whether submitted data is valid |
| Bootstrap | Responsive frontend framework |
| CDN | Distributed network for delivering web resources |
| Brute-Force Attack | Repeated attempts to guess credentials |
| DoS | Attack that makes a service unavailable |
| DDoS | Distributed attack that overwhelms a service |
| Rate Limiting | Restricts requests within a specified time period |
| Dynamic Content | Content generated from changing data |
| Template Inheritance | Reusing a common template layout |

## Key Takeaways

- HTML forms collect user input.
- GET and POST serve different purposes.
- Django provides built-in CSRF protection.
- Dynamic routing allows URLs to capture variable values.
- Middleware processes incoming requests and outgoing responses.
- Secure applications must protect against common web vulnerabilities.
- Password hashing protects stored passwords.
- Encryption protects information through reversible cryptographic processes.
- Django Forms simplify input validation.
- Bootstrap helps create responsive interfaces.
- CDNs improve content delivery and reduce latency.
- Brute-force attacks attempt to guess credentials.
- DoS and DDoS attacks target service availability.
- Rate limiting controls excessive requests and helps prevent abuse.
- Django templates display dynamic information.
- ORM allows applications to interact with databases.
- Dashboards can present database statistics.

---

**End of Lecture 04 Notes**
# PSEB Web Engineering — Learning Portfolio

<div align="center">

![Web Engineering](https://img.shields.io/badge/Track-Web%20Engineering-2563EB?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In%20Progress-F59E0B?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-CB3837?style=for-the-badge)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

A practical record of my journey through the **PSEB Web Engineering Bootcamp**, covering frontend development, Python programming, databases, Django, application security, authentication, authorization and REST API development.

[Weekly Progress](#-weekly-progress) · [Featured Project](#-featured-project) · [Project Showcase](#-project-showcase) · [Repository Structure](#-repository-structure)

</div>

---

## About This Repository

This repository documents my progress throughout the PSEB Web Engineering Bootcamp.

It brings together:

- Structured lecture notes and technical explanations
- Classroom activities and coding exercises
- Python programming and OOP implementations
- Database design, SQL and ER diagrams
- Django development and practical projects
- Authentication and role-based authorization
- Web application security concepts
- Static files, media files and image uploads
- REST API development using Django REST Framework
- Weekly assignments and learning resources

The focus is on understanding concepts, applying them through implementation, and maintaining organized, documented and reusable code.

## Learning Roadmap

```mermaid
flowchart LR
    A["Week 01<br/>HTML & CSS"] --> B["Week 02<br/>Python & OOP"]
    B --> C["Week 03<br/>Databases & Django"]
    C --> D["Week 04<br/>Forms & Security"]
    D --> E["Week 05<br/>Authentication & Static Files"]
    E --> F["Week 06<br/>Revision & API Fundamentals"]
    F --> G["Week 07<br/>Django REST Framework"]
```

## Technologies and Tools

| Category | Technologies |
|---|---|
| Frontend | HTML5, CSS3, JavaScript, Bootstrap 5 |
| Programming | Python |
| Backend | Django, Django REST Framework |
| Database | MySQL, SQL |
| Database Design | Navicat, ER Diagrams |
| API Development | REST APIs, JSON, HTTP Methods |
| Authentication | Django Authentication, Sessions |
| Authorization | Django Groups and Model Permissions |
| Development | VS Code |
| Version Control | Git, GitHub, GitHub Desktop |

---

## Weekly Progress

<details open>
<summary><strong>Week 01 — HTML & CSS | Web Fundamentals</strong></summary>

**Focus:** Understanding how websites and web applications work.

Topics:

- Introduction to web engineering
- Websites, webpages and web applications
- HTML structure and semantics
- CSS styling and layout
- JavaScript and interactivity
- Frontend and backend fundamentals
- Development tools and workflow

**Documentation:** [Explore Week 01 →](week-01-html-css/README.md)

</details>

<details open>
<summary><strong>Week 02 — Python Programming, OOP & Database Fundamentals</strong></summary>

**Focus:** Building programming foundations and understanding object-oriented concepts.

Topics:

- Variables, data types and operators
- Conditional statements, loops and functions
- Lists, tuples, sets and dictionaries
- Classes, objects and constructors
- Encapsulation, inheritance and polymorphism
- Abstraction and exception handling
- Virtual environments
- Introduction to Django and DBMS
- SQL and Entity Relationship diagrams

**Practical activities:**

| Activity | Concepts |
|---|---|
| Bank Account System | Classes, constructors and methods |
| Vehicle Inheritance | Inheritance and polymorphism |
| Shopping Database Design | SQL schema and ER modelling |
| Service Order System | Python programming fundamentals |

**Documentation:** [Explore Week 02 →](week-02-python/README.md)

</details>

<details open>
<summary><strong>Week 03 — Relational Databases & Django Development</strong></summary>

**Focus:** Building database-driven web applications using Django and MySQL.

Topics:

- Relational database concepts
- Database normalization (1NF, 2NF and 3NF)
- SQL queries and aggregate functions
- Primary, candidate and composite keys
- ER modelling and database relationships
- Django projects, applications and models
- URL routing and function-based views
- Templates and Django Template Language
- Django ORM and MVT architecture
- Static files and Django administration

**Main Project: Education Management System**

A Django application featuring:

- Department management
- Employee management
- Create, read, update and delete operations
- MySQL database integration
- ModelForms and input validation
- Dynamic dashboard statistics
- Bootstrap interface
- Django administration

**Documentation:** [Explore Week 03 →](week-03-django/README.md)

**Project:** [View Education Management System →](week-03-django/main-project/README.md)

</details>

<details open>
<summary><strong>Week 04 — Django Forms, Security & Dynamic Web Development</strong></summary>

**Focus:** Understanding secure form handling and dynamic web application development.

Topics:

- HTML forms and form attributes
- GET and POST requests
- CSRF protection
- Django middleware
- Dynamic URL routing
- Phishing, XSS and SQL injection
- Encryption, decryption and hashing
- Django Models and ModelForms
- Form validation
- Bootstrap components and CDN
- Dynamic content and templates
- DoS, DDoS and rate limiting
- Template inheritance
- Database-driven dashboards

The existing Education Management System serves as the practical reference for these concepts.

**Documentation:** [Explore Week 04 →](week-04-django-forms-and-security/README.md)

</details>

<details open>
<summary><strong>Week 05 — Authentication, Authorization & Static Files</strong></summary>

**Focus:** Implementing authentication, role-based authorization and media file handling in Django.

Topics:

- Python decorators, `*args`, `**kwargs` and `functools.wraps`
- Abstract methods and static methods
- Authentication vs. authorization
- Django login and logout
- Authentication routes and settings
- Protecting views with `login_required`
- Django Groups and model permissions
- Department Manager and Employee Manager roles
- Static files and media files
- CSS, JavaScript and image assets
- `ImageField`, `request.FILES` and file uploads
- SQL injection, XSS and CSRF
- SOLID principles, Blob Storage and Python libraries
- Django `ManyToManyField`

**Practical implementation:**

The Education Management System was extended with:

- A dedicated Sign In page.
- Django-based user authentication.
- Login and logout functionality.
- Protected application views.
- Separate Department Manager and Employee Manager roles.
- Group-based permissions and authorization.
- Permission-aware navigation and restricted access to management sections.
- Department logo upload functionality using Django `ImageField`.
- Media file configuration and image display in the application.
- Assignment management using a Many-to-Many relationship with employees.

**Documentation:** [Explore Week 05 →](week-05-authentication-and-static-files/README.md)

**Practical Project:** [Education Management System →](week-03-django/main-project/README.md)

</details>

<details open>
<summary><strong>Week 06 — Revision & API Fundamentals</strong></summary>

**Focus:** Revising web engineering concepts and understanding how APIs enable communication between applications.

Topics:

- Revision of Python and Django fundamentals
- Django models, views, templates and ORM
- CRUD operations
- Authentication and authorization
- Web application security concepts
- API fundamentals and architecture
- HTTP methods: GET, POST, PUT and DELETE
- JSON request and response formats
- HTTP status codes

**Practical work:**

Python-based API fundamentals practice covering request methods, JSON data, validation and response status codes.

**Documentation:** [Explore Week 06 →](week-06-revision-and-api-fundamentals/README.md)

</details>

<details open>
<summary><strong>Week 07 — Django REST Framework & APIs</strong></summary>

**Focus:** Building RESTful APIs and integrating API functionality into an existing Django application.

Topics:

- Django REST Framework installation and configuration
- ModelSerializer
- API views and URL routing
- Data serialization and deserialization
- Input validation
- CRUD operations through HTTP requests
- Authentication and permission-based authorization
- JSON request and response formats
- HTTP status codes
- Testing through the DRF Browsable API

**Practical implementation:**

Extended the Education Management System with Department and Employee REST API endpoints.

Implemented:

- `DepartmentSerializer`
- `EmployeeSerializer`
- Department API endpoints
- Employee API endpoints
- Name validation
- Employee salary validation
- Permission-based access to API operations
- 404 handling for missing records
- GET, POST, PUT and DELETE functionality

**API Testing:**

Employee API operations were tested successfully through the DRF Browsable API.

| Operation | HTTP Status | Result |
|---|---:|---|
| Create Employee | 201 Created | Passed |
| Update Employee | 200 OK | Passed |
| Delete Test Employee | 204 No Content | Passed |
| Retrieve Employee | 200 OK | Tested |

**Documentation:** [Explore Week 07 →](week-07-django-rest-framework-and-apis/README.md)

**Integrated Project:** [Education Management System →](week-03-django/main-project/README.md)

</details>

---

## Featured Project

### Education Management System

<sub>Python · Django · Django REST Framework · MySQL · Bootstrap 5</sub>

A database-driven web application developed as the central practical project throughout the bootcamp. It integrates frontend development, backend logic, database relationships, authentication, authorization and REST API functionality.

### Core Modules

| Module | Functionality |
|---|---|
| Dashboard | Dynamic department and employee statistics |
| Authentication | Dedicated Sign In page, login and logout |
| Departments | Create, view, update and delete departments |
| Department Logos | Upload and display department logo images |
| Employees | Create, view, update and delete employees |
| Assignments | Create assignments and associate multiple employees |
| Database | MySQL integration through Django ORM |
| Forms | ModelForms and input validation |
| Authorization | Department Manager and Employee Manager roles |
| Permissions | Django Groups and model-level permissions |
| REST API | Department and Employee API endpoints |
| Serialization | DepartmentSerializer and EmployeeSerializer |
| API Validation | Name and salary validation |
| API Authorization | Permission-based access to API operations |
| Administration | Django admin panel |
| Interface | Bootstrap styling and permission-aware navigation |

### Authentication & Authorization

The application includes a dedicated Sign In page and role-based access control.

Separate manager roles are configured:

- **Department Manager:** Access controlled through Department-related permissions.
- **Employee Manager:** Access controlled through Employee-related permissions.

Django authentication, Groups and model permissions are used to protect application functionality and restrict unauthorized operations.

### REST API Endpoints

**Department API**

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/departments/` | Retrieve all departments |
| POST | `/api/departments/` | Create a department |
| GET | `/api/departments/1/` | Retrieve one department |
| PUT | `/api/departments/1/` | Update a department |
| DELETE | `/api/departments/1/` | Delete a department |

**Employee API**

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/employees/` | Retrieve all employees |
| POST | `/api/employees/` | Create an employee |
| GET | `/api/employees/1/` | Retrieve one employee |
| PUT | `/api/employees/1/` | Update an employee |
| DELETE | `/api/employees/1/` | Delete an employee |

*Replace `1` with an existing database record ID.*

### Project Documentation

[Read Education Management System Documentation →](week-03-django/main-project/README.md)

---

## Project Showcase

Screenshots of the running application will be maintained here to demonstrate its interface and functionality.


**01 — Sign In Page**

![Education Management System Sign In](assets/screenshots/sign-in-page.png)

**02 — Dashboard**

![Education Management System Dashboard](assets/screenshots/education-management-dashboard.png)

**03 — Department Management**

![Department Management](assets/screenshots/department-management.png)

**04 — Employee Management**

![Employee Management](assets/screenshots/employee-management.png)

**05 — Department Manager Account**

![Department Manager Account](assets/screenshots/department-manager-account.png)

**06 — Department Manager Account**

![Employee Manager Account](assets/screenshots/employee-manager-account.png)


**07 — Department Logos**

![Department Logo Management](assets/screenshots/department-logos.png)

**08 — REST API**

![Django REST Framework API](assets/screenshots/rest-api.png)



---

## Repository Structure

```text
pseb-web-engineering-weekly-tasks/
│
├── README.md
├── .gitignore
│
├── assets/
│   └── screenshots/
│
├── week-01-html-css/
│   ├── README.md
│   ├── lecture-01-web-fundamentals/
│   ├── practice/
│   └── assignments/
│
├── week-02-python/
│   ├── README.md
│   ├── lecture-02-understanding-python/
│   ├── lecture-03-python-oop-and-django/
│   ├── practice/
│   └── assignments/
│
├── week-03-django/
│   ├── README.md
│   ├── lecture-01-relational-databases/
│   ├── lecture-02-django-applications-and-models/
│   ├── lecture-03-django-urls-views-templates-admin/
│   └── main-project/
│       └── education-management-system/
│           ├── api/
│           │   ├── __init__.py
│           │   ├── serializers.py
│           │   ├── views.py
│           │   └── urls.py
│           ├── academies/
│           ├── examination/
│           ├── programs/
│           ├── config/
│           ├── manage.py
│           └── requirements.txt
│
├── week-04-django-forms-and-security/
│   ├── README.md
│   ├── lecture-04-forms-security-and-dynamic-content/
│   │   ├── notes/
│   │   ├── activities/
│   │   └── resources/
│   └── assignments/
│
├── week-05-authentication-and-static-files/
│   ├── README.md
│   └── lecture-05-authentication-and-static-files/
│       └── notes/
│
├── week-06-revision-and-api-fundamentals/
│   ├── README.md
│   └── practice/
│       └── api_fundamentals_practice.py
│
└── week-07-django-rest-framework-and-apis/
    └── README.md
```

## How to Navigate

| Directory | Purpose |
|---|---|
| `notes/` | Lecture notes and explanations |
| `activities/` | Classroom practical work |
| `resources/` | Supporting learning resources |
| `practice/` | Independent exercises |
| `assignments/` | Formal assignments |
| `main-project/` | Integrated application development |
| `assets/` | Repository images and screenshots |

## Learning Workflow

```mermaid
flowchart TD
    A["Understand Concepts"] --> B["Document Notes"]
    B --> C["Complete Activities"]
    C --> D["Implement Practical Work"]
    D --> E["Test and Debug"]
    E --> F["Document Results"]
    F --> G["Commit and Push to GitHub"]
```

## Repository Goals

- Build strong web engineering fundamentals.
- Improve Python programming and problem-solving skills.
- Understand relational databases and SQL.
- Develop functional applications using Django.
- Implement authentication and permission-based access control.
- Understand static files, media files and secure file handling.
- Build and test REST APIs.
- Write maintainable and reusable code.
- Maintain professional documentation and version control practices.
- Build a practical portfolio demonstrating continuous learning and implementation.

---

<div align="center">

**Maintained by:** Nida Sheraz  
**Program:** PSEB Web Engineering Bootcamp  
**Track:** Web Engineering

</div>
# PSEB Web Engineering — Learning Portfolio

<div align="center">

![Web Engineering](https://img.shields.io/badge/Track-Web%20Engineering-2563EB?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In%20Progress-F59E0B?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

A practical record of my journey through the **PSEB Web Engineering Bootcamp**, covering frontend development, Python programming, databases, Django, application security and full-stack application development.

[Weekly Progress](#-weekly-progress) · [Featured Project](#-featured-project) · [Screenshots](#-project-showcase) · [Repository Structure](#-repository-structure)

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
- Authentication, authorization and web security concepts
- Weekly assignments and learning resources

The focus is on understanding concepts, applying them through implementation, and maintaining organized, documented code.

## Learning Roadmap

```mermaid
flowchart LR
    A["Week 01<br/>HTML & CSS"] --> B["Week 02<br/>Python & OOP"]
    B --> C["Week 03<br/>Databases & Django"]
    C --> D["Week 04<br/>Forms & Security"]
    D --> E["Week 05<br/>Authentication & Static Files"]
    E --> F["Further Development<br/>Projects & Practice"]
```

## Technologies and Tools

| Category | Technologies |
|---|---|
| Frontend | HTML5, CSS3, JavaScript, Bootstrap |
| Programming | Python |
| Backend | Django |
| Database | MySQL, SQL |
| Database Design | Navicat, ER Diagrams |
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
- MySQL integration
- ModelForms and validation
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

**Focus:** Applying authentication and role-based authorization, and understanding Django static and media file handling.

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

**Practical implementation:** Week 05 authentication and authorization work extends the existing Education Management System from Week 03. It uses Django Groups and model permissions to provide separate Department Manager and Employee Manager access, with protected views and permission-aware navigation.

The notes also cover department-logo upload functionality as a learning task; it should only be considered implemented once it has been added and tested in the project.

**Documentation:** [Explore Week 05 →](week-05-authentication-and-static-files/README.md)

**Practical Project:** [Education Management System →](week-03-django/main-project/README.md)

</details>

---

## Featured Project

### Education Management System

<sub>Django · Python · MySQL · Bootstrap · Django Authentication</sub>

A database-driven web application developed to practise backend development, database integration, access control and frontend presentation.

**Core modules**

| Module | Functionality |
|---|---|
| Dashboard | Dynamic department and employee statistics |
| Departments | Create, view, update and delete departments |
| Employees | Create, view, update and delete employees |
| Database | MySQL integration through Django ORM |
| Forms | ModelForms and input validation |
| Authentication | Login and protected application views |
| Authorization | Department Manager and Employee Manager roles using Django Groups and model permissions |
| Interface | Bootstrap components and permission-aware navigation |
| Administration | Django admin panel |

[Read Project Documentation →](week-03-django/main-project/README.md)

---

## Project Showcase

Real screenshots of the application will be displayed here.

**01 — Dashboard**

![Education Management System Dashboard](assets/screenshots/education-management-dashboard.png)

**02 — Department Management**

![Department Management](assets/screenshots/department-management.png)

**03 — Employee Management**

![Employee Management](assets/screenshots/employee-management.png)

**04 — Additional Application Screens**

Further screenshots will be added as the project evolves.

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
│
├── week-04-django-forms-and-security/
│   ├── README.md
│   ├── lecture-04-forms-security-and-dynamic-content/
│   │   ├── notes/
│   │   ├── activities/
│   │   └── resources/
│   └── assignments/
│
└── week-05-authentication-and-static-files/
    ├── README.md
    └── lecture-05-authentication-and-static-files/
        └── notes/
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
- Write maintainable and readable code.
- Maintain professional documentation and version control practices.

---

<div align="center">

**Maintained by:** Nida Sheraz  
**Program:** PSEB Web Engineering Bootcamp  
**Track:** Web Engineering

</div>

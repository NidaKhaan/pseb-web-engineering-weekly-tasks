# Week 03 — Lecture 02: Database Keys, ER Modelling and Django Applications

## 1. Database Keys

A database key is an attribute or combination of attributes used to identify records in a database table.

Keys help:
- Identify records.
- Maintain data integrity.
- Establish relationships between tables.
- Avoid unwanted duplicate records.

### 1.1 Candidate Key

A candidate key is an attribute, or a combination of attributes, that can uniquely identify each record in a table.

A table can have multiple candidate keys.

Example:

| employee_id | email | name |
|---|---|---|
| 101 | ali@example.com | Ali |
| 102 | sara@example.com | Sara |

Both `employee_id` and `email` can uniquely identify an employee. Therefore, both can be candidate keys, assuming email addresses must be unique.

### 1.2 Primary Key

A primary key is the candidate key selected to uniquely identify records in a table.

Characteristics:
- Must be unique.
- Cannot contain NULL values.
- A table has one primary key constraint.
- It can consist of one or multiple columns.

Example:

```sql
CREATE TABLE Employee (
    employee_id INT PRIMARY KEY,
    name VARCHAR(100)
);
```

Here, `employee_id` is the primary key.

### 1.3 Alternate Key

Alternate keys are candidate keys that were not selected as the primary key.

Example:

If `employee_id` and `email` are both candidate keys, and `employee_id` is selected as the primary key, then `email` becomes an alternate key.

### 1.4 Secondary Key

A secondary key is an attribute used to search, retrieve or group records.

Unlike a primary key, a secondary key does not necessarily have to be unique.

Example:

An employee table may contain:

| employee_id | name | department |
|---|---|---|
| 101 | Ali | IT |
| 102 | Sara | HR |
| 103 | Ahmed | IT |

The `department` field can be used as a secondary search key to retrieve employees belonging to IT.

### 1.5 Composite Key

A composite key consists of two or more columns that together uniquely identify a record.

Example: StudentCourse table.

| student_id | course_id | enrollment_date |
|---|---|---|
| 1 | 101 | 2026-01-10 |
| 1 | 102 | 2026-01-12 |
| 2 | 101 | 2026-01-15 |

The combination of `student_id` and `course_id` identifies each enrollment.

```sql
CREATE TABLE StudentCourse (
    student_id INT,
    course_id INT,
    enrollment_date DATE,
    PRIMARY KEY (student_id, course_id)
);
```

Neither column needs to be unique individually. Their combination must be unique.

## 2. ER Modelling

ER stands for Entity Relationship.

An Entity Relationship Model is used to represent the structure of a database visually.

It helps identify:
- Entities.
- Attributes.
- Relationships between entities.

### 2.1 Entity

An entity is an object or concept about which information is stored.

Examples:
- Student
- Employee
- Department
- Product
- Customer

In an ER diagram, entities are commonly represented using rectangles.

### 2.2 Attributes

Attributes describe the properties of an entity.

Example:

Employee:
- Employee ID
- Name
- Email
- Salary

In an ER diagram, attributes are commonly represented using ovals in traditional Chen notation.

### 2.3 Relationships

Relationships describe how entities are connected.

Example:

A department has multiple employees.

Entities:
- Department
- Employee

Relationship:
- Has / Belongs to

Common relationship cardinalities:

**One-to-One (1:1)**

One record in an entity is associated with one record in another entity.

**One-to-Many (1:N)**

One department can have multiple employees, but each employee belongs to one department.

**Many-to-Many (M:N)**

Multiple students can enroll in multiple courses.

A junction table is commonly used to implement a many-to-many relationship in a relational database.

### 2.4 Weak Attributes

A weak attribute is an attribute that cannot independently identify an entity.

It depends on another attribute or entity for its meaning or identification.

Example:

A dependent's name may not uniquely identify a dependent. It may need to be identified using the employee's ID together with the dependent's name.

**Note:** A weak attribute is different from a weak entity. A weak entity is an entity that depends on another entity for identification.

### 2.5 Derived Attributes

A derived attribute is an attribute whose value can be calculated from other stored attributes.

Example:

- Date of Birth
- Current Age

Age can be calculated using Date of Birth.

Storing both values may create inconsistency because age changes over time.

## 3. Django Applications

Django is a Python web framework used to build web applications.

A Django project can contain multiple applications. Each app handles a particular part or functionality of the overall project.

For example, an Education Management System can contain:

- Academies
- Examination
- Programs

Each application can have its own models, views, URLs and admin configuration.

### 3.1 Django Project vs Django Application

| Django Project | Django Application |
|---|---|
| Represents the overall website or system | Handles a particular functionality |
| Can contain multiple applications | Belongs to a project |
| Contains project-level configuration | Contains app-level files and logic |

### 3.2 Creating Django Applications

The following commands were listed in the instructor's material:

```bash
python manage.py startapp academies
```

```bash
python manage.py startapp examination
```

The Programs application can be created using:

```bash
python manage.py startapp programs
```

### 3.3 Registering Applications

After creating an app, register it in the project's `settings.py` file.

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'academies',
    'examination',
    'programs',
]
```

This allows Django to recognize the applications.

## 4. Important Django Application Files

### models.py

Defines the database structure through Python classes.

Models represent database tables, and their fields represent table columns.

### views.py

Contains the application logic that handles requests and generates responses.

### urls.py

Defines URL patterns that connect browser requests to the appropriate views.

### admin.py

Allows models to be registered with the Django administration interface.

## 5. Django Models

A Django model is a Python class that represents a database table.

Django ORM uses models to interact with database records.

### 5.1 Creating a Model

Example:

```python
from django.db import models

class Department(models.Model):
    title = models.CharField(max_length=255)
```

Explanation:
- `Department` is the model class.
- `models.Model` makes it a Django model.
- `title` is a model field.
- `CharField` stores text.
- `max_length=255` specifies the maximum length.

### 5.2 Common Django Model Field Types

| Field | Purpose |
|---|---|
| CharField | Stores short text |
| IntegerField | Stores integer values |
| BooleanField | Stores True or False |
| DateField | Stores dates |
| ForeignKey | Defines a many-to-one relationship |

Example:

```python
class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=150)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )
```

Here, each employee is associated with a department.

`on_delete=models.CASCADE` means employees associated with a department will also be deleted if that department is deleted. This is one possible deletion policy, so it must be chosen deliberately.

## 6. Database Mapping

Database mapping is the process of connecting application models with database tables and fields.

In Django:

- A model class represents a table.
- A model field represents a column.
- A model object represents a record.
- ForeignKey represents a relationship.

Example:

```python
class Department(models.Model):
    title = models.CharField(max_length=255)
```

Django maps this model to a database table.

The actual database table name is generated by Django unless a custom table name is specified.

## 7. Django Views

A Django view handles a web request and returns a response.

Views contain the logic that determines what information should be displayed or processed.

### 7.1 Function-Based Views

A function-based view is a Python function that accepts an HTTP request and returns an HTTP response.

Example:

```python
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Education Management System")
```

### 7.2 Request Handling

The request object contains information about the incoming request.

For example:
- Request method (GET or POST).
- Submitted form data.
- URL parameters.

### 7.3 Response Generation

A view processes the request and returns a response to the browser.

Examples:
- Displaying a message.
- Displaying database records.
- Returning an HTML page.

## 8. Education Management System Modules

The instructor's material identifies three application modules.

### Academies App

Responsible for academy-related information and functionality.

### Examination App

Responsible for examination-related information and functionality.

### Programs App

Responsible for program-related information and functionality.

These are separate applications within the same Django project.

## 9. Practical Tasks

The instructor's document lists these lab tasks:

1. Create the Academies app.
2. Create the Examination app.
3. Create the Programs app.
4. Define models.
5. Create database tables.
6. Connect views.

These tasks will be implemented in our Education Management System project.

## 10. Quick Revision

| Topic | Key idea |
|---|---|
| Candidate Key | Any candidate attribute set that uniquely identifies a record |
| Primary Key | Selected candidate key |
| Alternate Key | Candidate key not selected as primary |
| Secondary Key | Used for searching and retrieving records |
| Composite Key | Combination of two or more attributes |
| Entity | Object about which data is stored |
| Attribute | Property of an entity |
| Relationship | Connection between entities |
| Weak Attribute | Attribute dependent on another attribute or entity |
| Derived Attribute | Calculated from other attributes |
| Django Project | Overall web application |
| Django App | Individual functionality/module |
| models.py | Defines database models |
| views.py | Handles requests and generates responses |
| urls.py | Maps URLs to views |
| admin.py | Registers models for Django Admin |
| ForeignKey | Represents a many-to-one relationship |

## 11. Learning Checklist

- [ ] Understand all five database key types.
- [ ] Identify entities and attributes.
- [ ] Understand relationship cardinalities.
- [ ] Understand weak and derived attributes.
- [ ] Understand Django project vs application.
- [ ] Practise creating Django applications.
- [ ] Understand the purpose of Django application files.
- [ ] Create basic Django models.
- [ ] Understand model fields and ForeignKey.
- [ ] Understand function-based views.
- [ ] Connect models and views.

---


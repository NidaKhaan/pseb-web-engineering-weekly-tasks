# Week 06 — Revision & API Fundamentals

![Web Engineering](https://img.shields.io/badge/Web_Engineering-Revision-blue)
![Django](https://img.shields.io/badge/Django-Revision-092E20)
![APIs](https://img.shields.io/badge/API-Fundamentals-orange)
![Status](https://img.shields.io/badge/Status-Learning-yellow)

## Overview

Week 06 focused on revising previously covered Web Engineering and Django concepts and developing a basic understanding of APIs.

The purpose of this week was to strengthen existing knowledge, revisit important development concepts, and understand how applications communicate through APIs before implementing a practical REST API in Week 07.

## Topics Revised

### 1. Web Engineering Fundamentals
- Client-server architecture
- HTTP request and response cycle
- Frontend and backend responsibilities
- Static and dynamic web content
- Database integration

### 2. Python and Django
- Python functions, classes and OOP
- Django project and application structure
- Models, migrations and ORM
- Views, URLs and templates
- Forms and validation
- CRUD operations
- Django authentication and authorization
- Groups and model-level permissions
- Middleware and CSRF protection

### 3. Web Application Security
- Cross-Site Scripting (XSS)
- SQL Injection
- Cross-Site Request Forgery (CSRF)
- Authentication versus authorization
- Password hashing
- Secure handling of configuration and environment variables

These concepts were revised from earlier learning material. Their inclusion here does not imply that every security mechanism was newly implemented during Week 06.

## Introduction to APIs

An API (Application Programming Interface) allows different software applications to communicate and exchange information.

In web development, APIs commonly allow a frontend, mobile application or another service to interact with a backend.

### How an API works

1. A client sends an HTTP request.
2. The server receives and processes the request.
3. The server accesses or updates application data when required.
4. The server returns an HTTP response, commonly containing JSON.

### Common HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve information |
| POST | Create a resource |
| PUT | Replace or update a resource |
| PATCH | Partially update a resource |
| DELETE | Remove a resource |

### JSON

JSON (JavaScript Object Notation) is a lightweight data format commonly used for exchanging information between applications.

Example:

```json
{
    "name": "Computer Science",
    "description": "Computing and software fundamentals"
}
```

### Common HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

## Practical Connection

The Education Management System developed in Week 03 provides the existing application context for the API work.

The project already contains Department, Employee and Assignment models, along with authentication and role-based permissions.

Week 07 extends this existing application using Django REST Framework rather than creating a separate Django project.

## Learning Outcomes

- Revised important Web Engineering and Django concepts.
- Strengthened understanding of application security.
- Understood the purpose and structure of APIs.
- Learned the relationship between HTTP methods, JSON and status codes.
- Prepared for REST API implementation using Django REST Framework.


## Next Step

**Week 07 — Django REST Framework and API Development**

The next week focuses on building, securing and testing REST APIs using the existing Education Management System.

---

**Maintained by:** Nida Sheraz  
**Program:** PSEB Web Engineering Bootcamp  
**Track:** Web Engineering
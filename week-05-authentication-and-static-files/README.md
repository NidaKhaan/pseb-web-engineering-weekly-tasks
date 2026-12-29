# Week 05 — Authentication, Authorization & Static Files

## Overview

Week 05 covers Python decorators, Django authentication and authorization, static and media files, file uploads, and core web security concepts.

## Topics Covered

### Day 01 — Python Decorators
- Authentication vs. authorization
- Python decorators, `*args`, `**kwargs`, and `functools.wraps`
- Abstract methods and static methods

### Day 02 — Django Authentication System
- Django login and logout
- Authentication routes and settings
- Protecting views with `login_required`
- Department Manager and Employee Manager roles
- SQL injection, XSS, CSRF, Blob Storage, Python libraries, and SOLID principles

### Day 03 — Static Files & Media Files
- Django static files configuration
- CSS, JavaScript, and image assets
- Static files vs. user-uploaded media
- `ImageField`, `request.FILES`, and department logo uploads
- Media configuration and displaying uploaded images

## Practical Implementation

Week 05 practical work continues in the existing **Education Management System** from Week 03. A separate Django project is not required.

The existing project includes:
- Django login/authentication for protected pages
- Role-based authorization using Django Groups and model permissions
- A Department Manager role for department operations
- An Employee Manager role for employee operations
- Permission-aware navigation and protected CRUD views
- Existing static assets used by the project interface

The notes also describe department-logo uploads using `ImageField`, `MEDIA_ROOT`, `MEDIA_URL`, and `request.FILES`. Add this feature to the same project only if/when it is implemented; do not mark it complete merely because it appears in the lecture notes.

## Project Location

`week-03-django/main-project/education-management-system/`

## Learning Outcome

Understand how Django authenticates users, authorizes actions by role and permission, serves static assets, and handles uploaded media safely.

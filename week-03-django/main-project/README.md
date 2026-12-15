# Education Management System

A web-based Education Management System developed using Django and MySQL as part of the PSEB Web Engineering Bootcamp.

The application demonstrates database-driven web development through department and employee management, CRUD operations, form handling and a dynamic dashboard.

## Features

### Dashboard
- Dynamic employee count
- Dynamic department count
- Overview of application data

### Department Management
- Add departments
- View department records
- Update department information
- Delete departments

### Employee Management
- Add employees
- View employee records
- Update employee information
- Delete employee records

### Application Architecture
- Django models and migrations
- MySQL database integration
- ModelForms and form validation
- Function-based views
- URL routing
- Django Template Language
- Template inheritance
- Static files and custom CSS
- Bootstrap-based responsive interface

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Programming language |
| Django 5.2 | Backend web framework |
| MySQL 8.0 | Relational database |
| PyMySQL | MySQL database connectivity |
| python-dotenv | Environment variable management |
| HTML5 | Web page structure |
| CSS3 | Custom styling |
| Bootstrap 5.3 | Responsive UI components |
| Git and GitHub | Version control |

## Project Structure

```text
education-management-system/
├── academies/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── config/
├── examination/
├── programs/
├── static/
├── templates/
├── .env
├── manage.py
└── requirements.txt
```

> The `.env` file contains local configuration and must not be committed to version control. Use a separate environment file when configuring your own setup.

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/NidaKhaan/pseb-web-engineering-weekly-tasks.git
```

### 2. Navigate to the project

```bash
cd pseb-web-engineering-weekly-tasks/week-03-django/main-project/education-management-system
```

### 3. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the same directory as `manage.py` and configure your local database credentials.

Example configuration:

```env
DB_NAME=education_management
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=3306
```

Do not use real credentials in committed documentation.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## Learning Outcomes

Through this project, the following concepts were practised:

- Building Django applications
- Designing database models
- Connecting Django with MySQL
- Performing CRUD operations
- Handling GET and POST requests
- Validating user input through forms
- Retrieving database records using ORM
- Rendering dynamic content
- Organizing reusable templates
- Developing a responsive interface

## Project Context

This project is the practical implementation component of Week 03 of the PSEB Web Engineering Bootcamp.

It is maintained as part of the weekly learning repository rather than as a duplicated standalone project.
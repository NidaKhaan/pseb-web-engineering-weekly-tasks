# Week 03 — Lecture 01: Relational Databases and SQL

## 1. Relational Database Concepts

### What is a Database?

A database is an organized collection of data that allows information to be stored, managed, retrieved and updated efficiently.

Examples:
- A university database stores students, teachers, departments and courses.
- A shopping database stores customers, products and orders.
- A hospital database stores patients, doctors and appointments.

### What is a Relational Database?

A relational database stores information in tables (also called relations). Tables can be connected through relationships.

For example, an education management system might contain:

- Department
- Employee
- Student
- Course

Each table stores information about a particular entity.

### Tables, Rows and Columns

| Database term | Meaning |
|---|---|
| Table / Relation | Collection of related records |
| Row / Tuple | One individual record |
| Column / Attribute | A property describing the records |

Example: Department table

| id | title |
|---|---|
| 1 | Computer Science |
| 2 | Software Engineering |
| 3 | Accounts |

Here:
- `Department` is the table.
- `id` and `title` are columns.
- Each department entry is a row.

### Relationships Between Tables

Relationships connect records from different tables.

For example:

- One department can have multiple employees.
- Each employee belongs to a department.

This relationship can be represented using a foreign key.

## 2. Database Design

Database design is the process of planning how data will be organized before creating database tables.

A good database design helps reduce duplicate information and maintain data consistency.

### Steps in Database Design

**Step 1: Entity Identification**

Identify the main objects about which information needs to be stored.

Example:
- Department
- Employee
- Product
- Customer

**Step 2: Attribute Identification**

Identify the properties of each entity.

Example:

Department:
- Department ID
- Title

Employee:
- Employee ID
- Name
- Email
- Department ID

**Step 3: Entity Definition Before Table Creation**

Decide what information each entity will store and how entities will relate to each other.

**Step 4: Database Planning and Design**

Plan the tables, their attributes and their relationships before implementing the database.

## 3. Database Normalization

Normalization is a database design process used to organize data efficiently.

Its main purposes include:

- Removing unnecessary data redundancy.
- Improving data integrity.
- Organizing tables efficiently.

### Data Redundancy

Data redundancy means storing the same information repeatedly.

Example of an unorganized table:

| Employee | Department | Department Head |
|---|---|---|
| Ali | IT | Ahmed |
| Sara | IT | Ahmed |
| Hamza | Accounts | Bilal |

The department head's name is repeated for employees in the same department.

A better design separates departments and employees into related tables.

### First Normal Form (1NF)

A table follows 1NF when:
- Each column contains a single value in each row.
- There are no repeating groups of values.
- Each record can be identified individually.

Example of a problem:

| Student | Subjects |
|---|---|
| Ali | AI, Database, Python |

The `Subjects` field contains multiple values.

A better structure stores one subject per row:

| Student | Subject |
|---|---|
| Ali | AI |
| Ali | Database |
| Ali | Python |

### Second Normal Form (2NF)

A table follows 2NF when:
- It already satisfies 1NF.
- Every non-key attribute depends on the whole candidate key, not just part of a composite key.

This is particularly relevant when a table uses a composite key.

### Third Normal Form (3NF)

A table follows 3NF when:
- It already satisfies 2NF.
- Non-key attributes do not depend on other non-key attributes.

The objective is to keep information about separate entities in appropriate tables.

## 4. SQL Fundamentals

SQL stands for Structured Query Language.

It is used to communicate with relational databases.

Common SQL operations include:
- INSERT — add records.
- SELECT — retrieve records.
- WHERE — filter records.
- UPDATE — modify records.
- DELETE — remove records.

For the following examples, assume a table named `department` with columns `id` and `title`.

### INSERT Query

Used to add a new record.

```sql
INSERT INTO department(title)
VALUES ('Accounts');
```

`INSERT INTO` identifies the target table and columns, while `VALUES` provides the new data.

### SELECT Query

Used to retrieve records.

```sql
SELECT * FROM department;
```

The `*` retrieves all columns.

To retrieve specific columns:

```sql
SELECT id, title
FROM department;
```

### WHERE Clause

Used to filter records according to a condition.

```sql
SELECT id
FROM department
WHERE title = 'Accounts';
```

Only records matching the condition are returned.

### UPDATE Query

Used to modify existing records.

```sql
UPDATE department
SET title = 'Finance'
WHERE id = 1;
```

Important: Use an appropriate `WHERE` condition. Without it, all records in the table may be updated.

### DELETE Query

Used to remove records.

```sql
DELETE FROM department
WHERE id = 1;
```

Important: Without a `WHERE` condition, all records in the table may be deleted.

## 5. SQL Aggregate Functions

Aggregate functions perform calculations on a collection of records and return a summarized result.

| Function | Purpose |
|---|---|
| COUNT() | Counts records |
| SUM() | Calculates the total |
| AVG() | Calculates the average |
| MIN() | Finds the minimum value |
| MAX() | Finds the maximum value |

Example using an assumed `employee` table with a `salary` column:

```sql
SELECT COUNT(*)
FROM employee;
```

Counts all employees.

```sql
SELECT SUM(salary)
FROM employee;
```

Calculates the total salary.

```sql
SELECT AVG(salary)
FROM employee;
```

Calculates the average salary.

```sql
SELECT MIN(salary), MAX(salary)
FROM employee;
```

Finds the lowest and highest salaries.

## 6. GROUP BY

`GROUP BY` groups records that have the same value in a specified column.

It is commonly used with aggregate functions.

Example:

```sql
SELECT department_id, COUNT(*)
FROM employee
GROUP BY department_id;
```

This query counts the employees in each department.

Another example:

```sql
SELECT department_id, AVG(salary)
FROM employee
GROUP BY department_id;
```

This calculates the average salary for each department.

## 7. ORM — Object Relational Mapping

ORM stands for Object Relational Mapping.

It is a technique that allows developers to interact with relational databases using programming-language objects instead of writing SQL queries for every operation.

### Django ORM

Django provides a built-in ORM.

It maps:
- Django models to database tables.
- Model fields to database columns.
- Model objects to database records.

Example Django model:

```python
from django.db import models

class Department(models.Model):
    title = models.CharField(max_length=255)
```

Django uses this model to define a database table.

### Benefits of ORM

1. **Faster Development:** Common database operations can be performed through Python.
2. **Cleaner Code:** Developers can work with models instead of repeatedly writing SQL.
3. **Database Independence:** ORM supports different database backends, although database-specific behavior can still matter.
4. **Security:** ORM parameterizes ordinary queries, helping protect against SQL injection when used correctly.

### Django ORM Example

Create a department:

```python
Department.objects.create(title="Accounts")
```

Retrieve all departments:

```python
Department.objects.all()
```

Filter departments:

```python
Department.objects.filter(title="Accounts")
```

These examples will be practised in our Django project.

## 8. Quick Revision

| Topic | Key idea |
|---|---|
| Relational Database | Stores information in related tables |
| Table | Collection of records |
| Row | Individual record |
| Column | Attribute or property |
| Database Design | Planning entities, attributes and relationships |
| Normalization | Reduces redundancy and improves organization |
| 1NF | Atomic values and no repeating groups |
| 2NF | No partial dependency on a composite key |
| 3NF | No transitive dependency of non-key attributes |
| INSERT | Adds records |
| SELECT | Retrieves records |
| WHERE | Filters records |
| UPDATE | Modifies records |
| DELETE | Removes records |
| Aggregate Functions | Summarize data |
| GROUP BY | Groups records |
| ORM | Connects programming objects with database tables |
| Django ORM | Database interaction through Django models |

## 9. Practical Learning Checklist

- [ ] Understand relational database concepts.
- [ ] Identify entities and attributes.
- [ ] Understand relationships between tables.
- [ ] Understand the purpose of normalization.
- [ ] Practise 1NF, 2NF and 3NF concepts.
- [ ] Write INSERT and SELECT queries.
- [ ] Practise WHERE, UPDATE and DELETE.
- [ ] Use aggregate functions.
- [ ] Practise GROUP BY.
- [ ] Understand ORM and Django ORM.

---
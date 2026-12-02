# Python OOP, Data Structures & Django — Lecture 03

**Program:** PSEB Web Engineering Bootcamp  
**Week:** 02  
**Lecture:** 03  
**Subject:** Python Programming and Introduction to Django

---

## 1. Topics Covered

This lecture introduced the following concepts:

- Python loops
- Python virtual environments
- Python collection data types
- Object-Oriented Programming (OOP)
- Classes and objects
- Encapsulation
- Inheritance
- Polymorphism
- Abstraction
- `self` keyword
- Constructors
- Exception handling (`try` and `except`)
- Introduction to Django
- Database Management Systems (DBMS)
- Entity Relationship (ER) diagrams

## 2. Python Loops

Loops allow a programmer to execute a block of code repeatedly instead of writing the same instructions multiple times.

Python provides two main types of loops.

### 2.1 For Loop

A `for` loop iterates over a sequence or iterable.

Example:

```python
for number in range(1, 6):
    print(number)
```

Output:

```text
1
2
3
4
5
```

### 2.2 While Loop

A `while` loop executes repeatedly as long as its condition is true.

Example:

```python
number = 1

while number <= 5:
    print(number)
    number += 1
```

Output:

```text
1
2
3
4
5
```

**Key Difference:**

- `for` loops are commonly used to iterate over a sequence or a known range.
- `while` loops are useful when repetition depends on a condition.

---

## 3. Python Virtual Environment

A virtual environment is an isolated Python environment created for a particular project.

It allows different projects to maintain their own dependencies instead of sharing every installed package globally.

### Why Use a Virtual Environment?

- Keeps project dependencies separate.
- Helps avoid package-version conflicts.
- Makes project management easier.
- Supports reproducible development environments.

### Creating a Virtual Environment

First, navigate to your project directory.

```bash
python -m venv venv
```

Here:

- `python` runs the Python interpreter.
- `-m venv` executes Python's virtual environment module.
- `venv` is the environment directory name.

### Activating on Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### Activating on Windows Command Prompt

```cmd
venv\Scripts\activate.bat
```

### Installing a Package

```bash
python -m pip install django
```

### Deactivating the Environment

```bash
deactivate
```

**Important:** A virtual environment is project-specific. It is generally not committed to GitHub. Dependencies can instead be documented in a `requirements.txt` file.

---

## 4. Python Collection Data Types

Python provides built-in collection types for storing multiple values.

The four main collection types are:

1. List
2. Tuple
3. Set
4. Dictionary

Your handwritten notes mention arrays and four types alongside these data types. In Python terminology, these four are more accurately called built-in collection types. A Python `array` is a separate concept.

### 4.1 List

A list stores multiple items in an ordered and mutable collection.

Mutable means its elements can be changed after creation.

Example:

```python
students = ["Ali", "Sara", "Nida"]

print(students)

students.append("Ahmed")

print(students)
```

Output:

```text
['Ali', 'Sara', 'Nida']
['Ali', 'Sara', 'Nida', 'Ahmed']
```

**Characteristics:**

- Ordered
- Mutable
- Allows duplicate values
- Uses square brackets `[]`

### 4.2 Tuple

A tuple stores multiple items in an ordered but immutable collection.

Immutable means its elements cannot be reassigned after creation.

Example:

```python
coordinates = (10, 20, 30)

print(coordinates)
print(coordinates[0])
```

Output:

```text
(10, 20, 30)
10
```

**Characteristics:**

- Ordered
- Immutable
- Allows duplicate values
- Uses parentheses `()`

### 4.3 Set

A set stores unique elements without maintaining a guaranteed positional order.

Example:

```python
numbers = {10, 20, 30, 20}

print(numbers)
```

Output:

```text
{10, 20, 30}
```

**Characteristics:**

- Unordered
- Mutable collection
- Does not allow duplicate elements
- Uses curly brackets `{}`

### 4.4 Dictionary

A dictionary stores information as key-value pairs.

Example:

```python
student = {
    "name": "Nida",
    "age": 20,
    "course": "Artificial Intelligence"
}

print(student["name"])
print(student["course"])
```

Output:

```text
Nida
Artificial Intelligence
```

**Characteristics:**

- Stores key-value pairs
- Mutable
- Keys must be unique
- Uses curly brackets `{}`

### Collection Types Comparison

| Feature | List | Tuple | Set | Dictionary |
|---|---|---|---|---|
| Ordered | Yes | Yes | No guaranteed order | Yes |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Allowed | Allowed | Not allowed | Keys unique |
| Syntax | `[]` | `()` | `{}` | `{key: value}` |

---

## 5. Object-Oriented Programming (OOP)

Object-Oriented Programming is a programming approach that organizes software around classes and objects.

Instead of writing an entire program as separate instructions, OOP allows us to represent entities through objects containing data and behavior.

### Important OOP Concepts

- Class
- Object
- Encapsulation
- Inheritance
- Polymorphism
- Abstraction

### 5.1 Classes

A class is a blueprint or template used to create objects.

It defines the attributes and methods that its objects can have.

Example:

```python
class Student:
    name = "Nida"
    age = 20
```

### 5.2 Objects

An object is an instance of a class.

Example:

```python
class Student:
    name = "Nida"

student1 = Student()

print(student1.name)
```

Output:

```text
Nida
```

Here, `student1` is an object created from the `Student` class.

### 5.3 Attributes and Methods

**Attributes:** Variables associated with a class or object.

**Methods:** Functions defined inside a class that describe its behavior.

Example:

```python
class Student:

    def greet(self):
        print("Hello, Student!")

student1 = Student()
student1.greet()
```

---

## 6. The `self` Keyword

`self` refers to the current object of a class.

It allows instance methods to access and modify the attributes and other methods belonging to that object.

Example:

```python
class Student:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

student1 = Student("Nida")
student1.display()
```

Output:

```text
Nida
```

**Understanding `self.name`:**

- `self` refers to the current object.
- `name` is an attribute belonging to that object.
- `self.name = name` stores the supplied value in the object's attribute.

---

## 7. Constructor in Python

A constructor is a special initialization method that is automatically called when an object is created.

Python commonly uses the `__init__()` method for initializing object attributes.

Example:

```python
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Nida", 20)

print(student1.name)
print(student1.age)
```

Output:

```text
Nida
20
```

### Understanding the Constructor

- `__init__()` is called during object initialization.
- It receives values supplied when an object is created.
- It initializes the object's attributes.

---

## 8. Encapsulation

Encapsulation is an OOP concept that combines data and the methods operating on that data inside a class.

It also supports controlled access to an object's internal data.

Python uses naming conventions and name mangling to support this.

### Public Attributes

Public attributes can be accessed directly.

```python
class Student:
    def __init__(self):
        self.name = "Nida"

student = Student()

print(student.name)
```

### Private-Style Attributes

A double underscore prefix triggers name mangling in Python.

```python
class BankAccount:

    def __init__(self):
        self.__balance = 0

    def get_balance(self):
        return self.__balance

account = BankAccount()

print(account.get_balance())
```

Output:

```text
0
```

Here, `__balance` is intended to be accessed through the class's methods rather than directly.

**Important:** Python's double-underscore naming is not absolute security or strict private access. It uses name mangling to make accidental direct access harder.

---

## 9. Inheritance

Inheritance allows one class to acquire and extend the attributes and methods of another class.

The class being inherited from is called the parent or base class.

The class that inherits from it is called the child or derived class.

### Example

```python
class Vehicle:

    def start(self):
        print("Vehicle has started.")


class Bike(Vehicle):
    pass


class Car(Vehicle):
    pass


bike1 = Bike()
car1 = Car()

bike1.start()
car1.start()
```

Output:

```text
Vehicle has started.
Vehicle has started.
```

Both `Bike` and `Car` inherit the `start()` method from `Vehicle`.

### The `super()` Function

`super()` provides access to methods of the parent class.

Example:

```python
class Vehicle:

    def __init__(self):
        print("Vehicle constructor")


class Bike(Vehicle):

    def __init__(self):
        super().__init__()
        print("Bike constructor")


bike1 = Bike()
```

Output:

```text
Vehicle constructor
Bike constructor
```

---

## 10. Polymorphism

Polymorphism means one interface or method name can represent different behaviors depending on the object using it.

Example:

```python
class Bike:

    def move(self):
        print("Bike is moving on two wheels.")


class Car:

    def move(self):
        print("Car is moving on four wheels.")


bike1 = Bike()
car1 = Car()

bike1.move()
car1.move()
```

Output:

```text
Bike is moving on two wheels.
Car is moving on four wheels.
```

Both classes have a method called `move()`, but the behavior is different.

### Method Overriding

Method overriding occurs when a child class provides its own implementation of a method already defined in its parent class.

It is commonly used to achieve runtime polymorphism.

---

## 11. Abstraction

Abstraction means exposing essential functionality while hiding unnecessary implementation details.

Python supports abstract classes through the `abc` module.

### Basic Example

```python
from abc import ABC, abstractmethod


class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog barks.")


dog1 = Dog()
dog1.sound()
```

Output:

```text
Dog barks.
```

### Understanding the Example

- `ABC` is the base class for defining abstract classes.
- `@abstractmethod` identifies a method that subclasses must implement.
- `Dog` implements the required `sound()` method.

An abstract class cannot be instantiated while it still has unimplemented abstract methods.

**Lecture context:** Abstraction was introduced as a basic concept. The code above is an additional self-study example.

---

## 12. Exception Handling — try and except

Exception handling allows a program to handle runtime errors instead of terminating unexpectedly.

Python uses:

- `try`
- `except`
- `else`
- `finally`

### Basic Example

```python
try:
    number = int(input("Enter a number: "))
    print(number)

except ValueError:
    print("Please enter a valid integer.")
```

### Understanding the Example

1. The `try` block contains code that may produce an error.
2. The `except` block handles the specified error.
3. `ValueError` occurs when a value cannot be converted into the requested type.

### Using finally

```python
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input.")

finally:
    print("Program execution completed.")
```

The `finally` block executes whether an exception occurs or not.

---

## 13. Bank Account Class — Classroom Concept

Your handwritten notes show a `BankAccount` class with:

- An initial balance of zero
- A constructor
- A credit method
- A debit method
- A method to retrieve the balance

The following is a cleaned-up implementation of that class.

```python
class BankAccount:

    def __init__(self):
        self.__balance = 0
        print("Welcome to your account!")

    def credit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount credited successfully.")
        else:
            print("Invalid credit amount.")

    def debit(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Amount debited successfully.")
        else:
            print("Invalid amount or insufficient balance.")

    def get_balance(self):
        return self.__balance


account = BankAccount()

account.credit(800)
account.debit(200)

print("Current Balance:", account.get_balance())
```

Output:

```text
Welcome to your account!
Amount credited successfully.
Amount debited successfully.
Current Balance: 600
```

### Explanation

| Component | Purpose |
|---|---|
| `BankAccount` | Defines the class |
| `__init__()` | Initializes the account |
| `__balance` | Stores the account balance |
| `credit()` | Adds money |
| `debit()` | Deducts money |
| `get_balance()` | Returns the current balance |

This example applies encapsulation by keeping the balance as a private-style attribute and modifying it through methods.

---

## 14. Introduction to Django

Django is a high-level Python web framework used to develop web applications.

It provides built-in tools and features that help developers build applications efficiently.

### Topics Introduced in the Lecture

- Introduction to Django
- Creating Django applications (apps)
- Database-related concepts
- ER diagrams

### Django Project vs Django App

A Django project represents the overall web application configuration.

A Django app is a component within the project that handles a particular feature or responsibility.

For example, an online shopping project could contain:

- Products app
- Accounts app
- Orders app

### Basic Django Commands

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install Django:

```bash
python -m pip install django
```

Create a Django project:

```bash
django-admin startproject myproject
```

Move into the project:

```bash
cd myproject
```

Create a Django application:

```bash
python manage.py startapp products
```

Run the development server:

```bash
python manage.py runserver
```

These commands are provided as supplementary learning material for the Django introduction.

---

## 15. Database Management System (DBMS)

A Database Management System is software used to create, store, organize, retrieve and manage data.

It provides an organized way to interact with databases.

### Basic Database Concepts

- Database: An organized collection of data.
- Table: Stores related data in rows and columns.
- Record: A single row in a table.
- Field: A column representing an attribute.
- Primary Key: Uniquely identifies a record.
- Foreign Key: Establishes a relationship with another table.

### Navicat

Navicat is a database management and development tool.

It provides a graphical interface for working with databases, managing tables and executing SQL queries.

**Lecture activity:** Use Navicat to create a DBMS structure and generate tables.

---

## 16. Entity Relationship (ER) Diagram

An Entity Relationship Diagram represents the structure and relationships of a database.

It helps developers understand how information is organized before creating database tables.

### Main Components

**Entity:** An object or concept about which information is stored.

Example: Customer, Product, Order.

**Attribute:** A property describing an entity.

Example: Customer ID, Name, Email.

**Relationship:** Describes how entities are associated.

Example: A customer places an order.

### Common Relationship Types

| Relationship | Meaning |
|---|---|
| One-to-One (1:1) | One record is associated with one other record |
| One-to-Many (1:N) | One record is associated with multiple records |
| Many-to-Many (M:N) | Multiple records can be associated with multiple records |

### Shopping System Example

A shopping system may contain the following entities:

- Customer
- Product
- Order
- Order Item
- Category

These entities will be explored in the separate database design activity.

---

## 17. Quick Revision

| Topic | Main Purpose |
|---|---|
| Loops | Repeat instructions |
| Virtual Environment | Isolate project dependencies |
| List | Ordered, mutable collection |
| Tuple | Ordered, immutable collection |
| Set | Collection of unique elements |
| Dictionary | Store key-value pairs |
| Class | Blueprint for objects |
| Object | Instance of a class |
| `self` | Refers to the current instance |
| Constructor | Initializes objects |
| Encapsulation | Combines data and related methods with controlled access |
| Inheritance | Reuse and extend another class |
| Polymorphism | Different behaviors through a common interface |
| Abstraction | Hide implementation details |
| Exception Handling | Handle runtime errors |
| Django | Python web framework |
| DBMS | Manage databases |
| ER Diagram | Represent database entities and relationships |

---

## 18. Lecture 03 Learning Summary

This lecture introduced important Python programming concepts, particularly Object-Oriented Programming.

The practical focus included:

1. Understanding Python collection types.
2. Working with classes and objects.
3. Implementing encapsulation.
4. Understanding inheritance and polymorphism.
5. Exploring abstraction.
6. Creating a BankAccount class.
7. Handling exceptions.
8. Exploring Python virtual environments.
9. Getting an introduction to Django.
10. Understanding database design through ER diagrams.

**End of Lecture 03 Notes**


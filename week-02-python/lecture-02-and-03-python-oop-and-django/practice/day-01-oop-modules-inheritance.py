"""
Week 03 - Day 1
Practice: classes, objects, modules and inheritance

This file imports a helper function from employee_utils.py,
which demonstrates using a separate Python module.
"""

from employee_utils import format_employee_name


class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}.")


class Employee(Person):
    def __init__(self, name, job_title):
        super().__init__(name)
        self.job_title = job_title

    def show_role(self):
        print(f"{self.name} works as a {self.job_title}.")


# Create objects
person = Person("Sara")
employee = Employee("Ali", "Software Developer")

person.introduce()
employee.introduce()
employee.show_role()

# Use a function from another module
print(format_employee_name("  nida sheraz  "))

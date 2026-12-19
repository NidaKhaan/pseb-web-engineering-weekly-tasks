"""
Week 02 - Day 1
Practice: variables, data types, operators and print()
"""

# Variables and common data types
student_name = "Ayesha"       # str
student_age = 20              # int
attendance_percentage = 92.5  # float
is_enrolled = True            # bool

print("Student:", student_name)
print("Age:", student_age)
print("Attendance:", attendance_percentage)
print("Enrolled:", is_enrolled)

# Check data types
print(type(student_name))
print(type(student_age))
print(type(attendance_percentage))
print(type(is_enrolled))

# Arithmetic operators
first_number = 12
second_number = 5

print("Addition:", first_number + second_number)
print("Multiplication:", first_number * second_number)

# A few additional common operators
print("Subtraction:", first_number - second_number)
print("Division:", first_number / second_number)
print("Floor division:", first_number // second_number)
print("Remainder:", first_number % second_number)

# String concatenation and formatted output
print("Welcome, " + student_name)
print(f"{student_name} is {student_age} years old.")

# Practice: change the values and observe the output.

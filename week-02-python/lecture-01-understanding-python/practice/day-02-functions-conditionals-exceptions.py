"""
Week 02 - Day 2
Practice: functions, if/else conditions and try/except
"""

# Function declaration and function call
def calculate_total(price, quantity):
    return price * quantity


item_price = 250
item_quantity = 3
total = calculate_total(item_price, item_quantity)
print("Total:", total)

# Conditional if/else
marks = 76

if marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "Needs improvement"

print("Grade:", grade)

# Exception handling with try/except
try:
    number = int(input("Enter a number: "))
    print("Double:", number * 2)
except ValueError:
    print("Invalid input. Please enter a whole number.")

# Practice: write a function that checks whether a number is even or odd.

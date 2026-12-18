"""
Week 02 - Day 3
Practice: lists, tuples, loops, input and type casting
"""

# User input and type casting
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Hello {name}. Next year you will be {age + 1}.")

# List: ordered and mutable
subjects = ["Python", "HTML", "CSS"]
subjects.append("Django")
print("Subjects:", subjects)

# Loop through a list
for subject in subjects:
    print("Studying:", subject)

# Tuple: ordered and immutable
days = ("Monday", "Tuesday", "Wednesday")
print("Days:", days)

for day in days:
    print(day)

# While loop
counter = 1
while counter <= 3:
    print("Count:", counter)
    counter += 1

# Practice: ask for three numbers, store them in a list,
# and print their sum and average.

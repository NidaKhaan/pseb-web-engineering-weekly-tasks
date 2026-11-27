# Python Programming — Lecture 02
## Understanding Python

**Week:** 02  
**Lecture:** 02  
**Topic:** Python Programming Fundamentals

> These notes expand the Python topics listed for Lecture 02 into beginner-friendly explanations and examples for independent study.

---

## 1. Introduction to Python

Python is a high-level, general-purpose programming language known for its readable syntax.

It is used in areas such as:

- Web development
- Artificial Intelligence
- Machine Learning
- Data Science
- Automation
- Software development

### First Python Program

```python
print("Hello, World!")
```

**Explanation:**

- `print()` is a built-in Python function.
- It displays information in the output.
- `"Hello, World!"` is a string.

---

## 2. Variables

A variable is a named reference used to store a value so that it can be accessed and used in a program.

### Example

```python
name = "Nida"
age = 20
marks = 85.5

print(name)
print(age)
print(marks)
```

### Understanding Variables

| Variable | Value | Data Type |
|---|---|---|
| name | "Nida" | String |
| age | 20 | Integer |
| marks | 85.5 | Float |

### Common Data Types

| Data Type | Description | Example |
|---|---|---|
| `int` | Whole numbers | `age = 20` |
| `float` | Decimal numbers | `price = 99.5` |
| `str` | Text | `name = "Ali"` |
| `bool` | True or False | `is_active = True` |

### Checking a Variable's Type

Python provides the `type()` function.

```python
age = 20

print(type(age))
```

Output:

```text
<class 'int'>
```

### Variable Naming Rules

- A variable name must start with a letter or underscore.
- It cannot start with a number.
- Variable names are case-sensitive.
- Spaces are not allowed.
- Reserved Python keywords cannot be used as variable names.

Good examples:

```python
student_name = "Ali"
total_marks = 450
user_age = 21
```

---

## 3. Operators

Operators are symbols or keywords used to perform operations on values and variables.

### A. Arithmetic Operators

Used for mathematical calculations.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition | `10 + 5` | 15 |
| `-` | Subtraction | `10 - 5` | 5 |
| `*` | Multiplication | `10 * 5` | 50 |
| `/` | Division | `10 / 5` | 2.0 |
| `//` | Floor division | `11 // 2` | 5 |
| `%` | Modulus (remainder) | `11 % 2` | 1 |
| `**` | Exponentiation | `2 ** 3` | 8 |

Example:

```python
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
```

### B. Assignment Operators

Used to assign or update variable values.

| Operator | Example | Equivalent |
|---|---|---|
| `=` | `x = 10` | Assign 10 |
| `+=` | `x += 5` | `x = x + 5` |
| `-=` | `x -= 5` | `x = x - 5` |
| `*=` | `x *= 2` | `x = x * 2` |
| `/=` | `x /= 2` | `x = x / 2` |

Example:

```python
number = 10
number += 5

print(number)
```

Output:

```text
15
```

### C. Comparison Operators

Comparison operators compare two values and return a Boolean result (`True` or `False`).

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

Example:

```python
a = 10
b = 20

print(a == b)
print(a != b)
print(a < b)
```

Output:

```text
False
True
True
```

---

## 4. Logical Operators

Logical operators combine or modify conditions.

Python has three main logical operators.

### A. AND

Returns `True` when both conditions are true.

```python
age = 22
has_id = True

print(age >= 18 and has_id)
```

Output:

```text
True
```

### B. OR

Returns `True` when at least one condition is true.

```python
has_email = False
has_phone = True

print(has_email or has_phone)
```

Output:

```text
True
```

### C. NOT

Reverses a Boolean value.

```python
is_logged_in = True

print(not is_logged_in)
```

Output:

```text
False
```

### Quick Comparison

| Operator | Condition |
|---|---|
| `and` | Both conditions must be true |
| `or` | At least one condition must be true |
| `not` | Reverses the condition |

---

## 5. Loops

Loops are used to repeat a block of code multiple times.

Python provides two commonly used loops:

- `for` loop
- `while` loop

### A. For Loop

A `for` loop iterates over a sequence or other iterable.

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

**Understanding `range(1, 6)`:**

- Starting value: 1
- Ending boundary: 6
- The ending boundary is excluded.

### B. While Loop

A `while` loop continues executing as long as its condition remains true.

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

**Important:** Always make sure a `while` loop has a condition that can eventually become false. Otherwise, it may create an infinite loop.

### For Loop vs While Loop

| For Loop | While Loop |
|---|---|
| Iterates over a sequence or iterable | Repeats while a condition is true |
| Often used when iterating through known items | Often used when repetition depends on a condition |

---

## 6. Functions

A function is a reusable block of code designed to perform a particular task.

Functions help organize code and avoid unnecessary repetition.

### Defining a Function

Python uses the `def` keyword to define a function.

```python
def greet():
    print("Hello, Student!")

greet()
```

Output:

```text
Hello, Student!
```

### Functions with Parameters

Parameters allow a function to receive information.

```python
def greet(name):
    print("Hello", name)

greet("Nida")
```

Output:

```text
Hello Nida
```

Here:
- `name` is a parameter.
- `"Nida"` is the argument passed to the function.

### Functions with Return Values

The `return` keyword sends a result back to the caller.

```python
def add(a, b):
    return a + b

result = add(10, 20)

print(result)
```

Output:

```text
30
```

### Why Use Functions?

- Reuse code.
- Improve readability.
- Organize large programs.
- Reduce code duplication.
- Make debugging easier.

---

## 7. Basic Git Commands

Git is a version control system that tracks changes in a project.

### Common Commands

| Command | Purpose |
|---|---|
| `git init` | Initialize a Git repository |
| `git status` | Check working tree status |
| `git add .` | Stage changes |
| `git commit -m "message"` | Save a commit |
| `git log` | View commit history |
| `git pull` | Fetch and integrate remote changes |
| `git push` | Upload local commits to a remote repository |
| `git clone URL` | Copy a remote repository locally |

### Basic Git Workflow

```bash
git status
git add .
git commit -m "feat: add Python practice"
git push
```

**Workflow explanation:**

1. `git status` checks which files have changed.
2. `git add .` stages changes.
3. `git commit` records the staged changes.
4. `git push` sends committed changes to the remote repository.

---

## 8. Quick Revision

| Concept | Purpose |
|---|---|
| Variables | Store and reference values |
| Data Types | Describe the kind of data |
| Arithmetic Operators | Perform calculations |
| Assignment Operators | Assign or update values |
| Comparison Operators | Compare values |
| Logical Operators | Combine or reverse conditions |
| Loops | Repeat instructions |
| Functions | Reuse blocks of code |
| Git | Track project changes |

---

## 9. Key Takeaways

- Variables allow programs to work with stored values.
- Operators perform calculations and comparisons.
- Logical operators combine conditions.
- Loops automate repetitive tasks.
- Functions organize code into reusable blocks.
- Git helps track and manage changes in a software project.

---

**End of Lecture 02 Notes**

**Next:** Independent Python practice and classroom activities.

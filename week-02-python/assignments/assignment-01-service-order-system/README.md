# Assignment 01 — Service Order System

## Overview

The Service Order System is a beginner-level Python console application developed as part of the PSEB Web Engineering Bootcamp.

It collects customer information, displays available services, calculates service charges, and generates a formatted order receipt.

## Features

- Customer information input
- Name and area validation
- Phone number validation
- Removal of spaces and dashes from phone numbers
- Three service options
- Additional-hours charge calculation
- Automatic total bill calculation
- Formatted service order receipt

## Available Services

| Service | Base Charges | Additional Hour |
|---|---:|---:|
| AC Service | Rs. 1,000 | Rs. 800 |
| Carpenter | Rs. 1,200 | Rs. 800 |
| Electrician | Rs. 1,500 | Rs. 900 |

## Technologies Used

- Python
- VS Code

## Python Concepts Applied

- Variables and constants
- User input and output
- Type conversion
- Conditional statements (`if`, `elif`, `else`)
- String methods (`strip()`, `replace()`, `isdigit()`)
- String length (`len()`)
- Basic validation
- Arithmetic operations
- Formatted strings (f-strings)
- Program termination using `sys.exit()`

## Billing Formula

**Total Bill = Base Charges + (Additional Hours × Hourly Rate)**

## How to Run

Make sure Python is installed.

1. Open the assignment folder in VS Code.
2. Open the integrated terminal.
3. Run:

```bash
python main.py
```

4. Follow the prompts to enter customer details and select a service.

## Validation

The application checks:

- Customer name cannot be empty.
- Area cannot be empty.
- Phone number must contain exactly 11 digits after removing spaces and dashes.
- Additional hours must be a positive whole number.
- Service selection must be between 1 and 3.

## Testing

The following scenarios were tested:

- AC Service bill calculation
- Carpenter bill calculation
- Electrician bill calculation
- Invalid phone number
- Invalid service selection
- Empty customer name

## Project Structure

```text
assignment-01-service-order-system/
├── README.md
└── main.py
```

---

**Program:** PSEB Web Engineering Bootcamp  
**Assignment:** 01 — Service Order System  
**Language:** Python

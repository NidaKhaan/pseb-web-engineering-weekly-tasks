
import sys

# Application
APP_NAME = "Service Order System"
LINE = "=" * 50

# Service Charges
AC_SERVICE = 1000
CARPENTER = 1200
ELECTRICIAN = 1500

AC_HOUR_RATE = 800
CARPENTER_HOUR_RATE = 800
ELECTRICIAN_HOUR_RATE = 900

# Application Header
print(LINE)
print(f"{APP_NAME:^50}")
print(LINE)

# Customer Information
customer_name = input("Enter your name: ").strip()
area = input("Enter your area: ").strip()
phone = input("Enter your phone number: ").strip()

# Validate customer details
if customer_name == "":
    sys.exit("Error: Name cannot be empty.")

if area == "":
    sys.exit("Error: Area cannot be empty.")

# Remove spaces and dashes from phone number
phone = phone.replace(" ", "").replace("-", "")

if len(phone) != 11 or not phone.isdigit():
    sys.exit("Error: Phone number must contain exactly 11 digits.")

# Enter Additional Hours
hours_input = input("Enter additional hours: ").strip()

if not hours_input.isdigit() or int(hours_input) <= 0:
    sys.exit("Error: Please enter a valid positive number of hours.")

hours = int(hours_input)

# Display Available Services
print("\nAvailable Services")
print("-" * 50)

print(f"1. AC Service   : Rs. {AC_SERVICE:,} + Rs. {AC_HOUR_RATE:,}/hour")
print(f"2. Carpenter    : Rs. {CARPENTER:,} + Rs. {CARPENTER_HOUR_RATE:,}/hour")
print(f"3. Electrician  : Rs. {ELECTRICIAN:,} + Rs. {ELECTRICIAN_HOUR_RATE:,}/hour")

# Service Selection
choice = input("\nSelect your service (1-3): ").strip()

if not choice.isdigit():
    sys.exit("Error: Invalid selection.")

choice = int(choice)

# Calculate Bill
if choice == 1:
    service = "AC Service"
    base_fee = AC_SERVICE
    hourly_rate = AC_HOUR_RATE

elif choice == 2:
    service = "Carpenter"
    base_fee = CARPENTER
    hourly_rate = CARPENTER_HOUR_RATE

elif choice == 3:
    service = "Electrician"
    base_fee = ELECTRICIAN
    hourly_rate = ELECTRICIAN_HOUR_RATE

else:
    sys.exit("Error: Please select a valid service.")

additional_charges = hours * hourly_rate
total_bill = base_fee + additional_charges

# Order Receipt
print("\n" + LINE)
print(f"{'SERVICE ORDER RECEIPT':^50}")
print(LINE)

print(f"Customer Name       : {customer_name}")
print(f"Area                : {area}")
print(f"Phone Number        : {phone}")
print(f"Selected Service    : {service}")
print(f"Additional Hours    : {hours}")

print("-" * 50)

print(f"Base Charges        : Rs. {base_fee:,}")
print(f"Additional Charges  : Rs. {additional_charges:,}")

print(LINE)
print(f"Total Bill Payable  : Rs. {total_bill:,}")
print(LINE)

print("\nThank you for your order!")
print(f"Our representative will arrive at {area}.")
print("Representative Contact: 03001231234")
print(LINE)
NotImplemented
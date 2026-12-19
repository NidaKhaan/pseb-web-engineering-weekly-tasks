
# Bank Account System

class BankAccount:

    def __init__(self):
        self.__balance = 0  # Private balance
        print("Welcome to your bank account!")

    # Add money to the account
    def credit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Rs. {amount:,} credited successfully.")
        else:
            print("Please enter a valid amount.")

    # Withdraw money from the account
    def debit(self, amount):
        if amount <= 0:
            print("Please enter a valid amount.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount
            print(f"Rs. {amount:,} debited successfully.")

    # Display current balance
    def get_balance(self):
        return self.__balance


# Create an account object
account = BankAccount()

while True:
    print("\n1. Credit Money")
    print("2. Debit Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Select an option: ").strip()

    if choice == "1":
        try:
            amount = float(input("Enter amount to credit: "))
            account.credit(amount)
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "2":
        try:
            amount = float(input("Enter amount to debit: "))
            account.debit(amount)
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "3":
        print(f"Current Balance: Rs. {account.get_balance():,.2f}")

    elif choice == "4":
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid selection. Please try again.")

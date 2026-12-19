"""
Week 03 - Day 1
Practice: encapsulation with a simple bank balance example
"""


class BankAccount:
    def __init__(self, account_holder, opening_balance=0):
        self.account_holder = account_holder
        self.__balance = opening_balance  # Name-mangled attribute

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        self.__balance += amount
        print(f"Deposit successful. Balance: {self.__balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount
            print(f"Withdrawal successful. Balance: {self.__balance}")

    def get_balance(self):
        return self.__balance


account = BankAccount("Nida", 5000)
account.deposit(1500)
account.withdraw(1000)
print("Account holder:", account.account_holder)
print("Current balance:", account.get_balance())

# The balance is accessed through methods rather than directly.

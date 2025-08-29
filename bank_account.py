# Assignment 1: Bank Account Class Example 🏦

class BankAccount:
    # Constructor to initialize object
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    # Method to deposit money
    def deposit(self, amount):
        self.balance += amount
        print(f"💰 {amount} deposited. New balance: {self.balance}")

    # Method to withdraw money
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"🏧 {amount} withdrawn. New balance: {self.balance}")
        else:
            print("⚠️ Insufficient funds!")

    # Method to check balance
    def check_balance(self):
        print(f"📊 Balance for {self.owner}: {self.balance}")


# Example usage
acc1 = BankAccount("001", "Alice", 500)
acc1.deposit(200)
acc1.withdraw(100)
acc1.check_balance()

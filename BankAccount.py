
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount


# Test Code

account = BankAccount("Ali", 5000)

print("Owner:", account.owner)
print("Initial Balance:", account.balance)

account.deposit(2000)
print("After Deposit:", account.balance)

account.withdraw(1000)
print("After Withdraw:", account.balance)

try:
    account.balance = -500
except ValueError as error:
    print("Error:", error)




    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount





account = BankAccount("Ali", 5000)

print(account.balance)

account.deposit(2000)
print(account.balance)

account.withdraw(1000)
print(account.balance)

try:
    account.balance = -500
except ValueError as error:
    print("Error:", error)

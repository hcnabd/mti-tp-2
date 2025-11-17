class BankAccount:
    _account_counter = 1

    def __init__(self, owner, initial_balance=0):
        self.__owner = owner
        self.__balance = initial_balance
        self.account_number = BankAccount._account_counter
        BankAccount._account_counter += 1

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal amount must be positive")
        if amount > self.__balance:
            raise ValueError("insufficient balance")
        self.__balance -= amount
        return self.__balance

    def get_balance(self):
        return self.__balance

acc1 = BankAccount("Houcine", 9999999999999)
acc2 = BankAccount("Yasser", 9)

print("Account Number:", acc1.account_number)
print("Owner balance:", acc1.get_balance())

acc1.deposit(500)
print("After deposit:", acc1.get_balance())

acc1.withdraw(300)
print("After withdrawal:", acc1.get_balance())

try:
    print(acc1.__balance)
except AttributeError as e:
    print(e)
try:
    print(acc1.__owner)
except AttributeError as e:
    print(e)

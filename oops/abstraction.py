class BankAccount:
    def __init__(self, acc_number, name, balance):
        self.acc_number = acc_number
        self.name = name
        self.__balance = balance  # private variable

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient funds")

    def get_balance(self):
        return self.__balance

acc = BankAccount("123456", "John Doe", 1000)
acc.deposit(500)
print(acc.get_balance())
# acc.__balance  ❌ not accessible directly (Encapsulation)

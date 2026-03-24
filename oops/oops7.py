class Atm:
    def __init__(self, balance, pin):
        self.__balance = balance
        self.__pin = pin
    
    def deposit(self, amount):
        self.__balance += amount
        print("Amount deposited successfully")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawl successfully")
        else:
            print("Insufficient balance")

    def show_balance(self):
        print("Current balance is: ", self.__balance)

sbi = Atm(3000, 1399)

sbi.show_balance()
sbi.deposit(6000)
sbi.show_balance()
sbi.withdraw(4000)

sbi.__balance = 10000000
sbi.__pin = 2930
sbi.show_balance()

# print(sbi.__balance)

sbi._Atm__balance = 10500
print(sbi._Atm__balance)

sbi.show_balance()

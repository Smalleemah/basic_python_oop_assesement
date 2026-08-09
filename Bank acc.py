class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful.")
        else:
            print("Deposit amount must be greater than zero.")


account = BankAccount(1000)

print("Current balance:", account.get_balance())

account.deposit(500)

print("New balance:", account.get_balance())

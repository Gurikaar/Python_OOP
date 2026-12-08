class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self, new_balance):
        if new_balance < 0:
             print("Invalid balance")
        else:
            self.__balance = new_balance
           

person = BankAccount("Priya", 5000)
print(f"Account Holder: {person.account_holder}")
print(f"Initial Balance: {person.get_balance()}")

person.set_balance(10000)
print(f"After updating balance: {person.get_balance()}")

person.set_balance(-1000)
print(f"After updating balance: {person.get_balance()}")

person.set_balance(0)
print(f"After updating balance: {person.get_balance()}")




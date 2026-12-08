class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance


#accessing the mangled attribute modifies the original attribute.

person = BankAccount(5000)
person._BankAccount__balance = 20000
print(person.get_balance())


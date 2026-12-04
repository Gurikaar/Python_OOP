class BankAccount:

    def __init__(self, account_holder, account_type, balance):
        self.account_holder = account_holder
        self._account_type = account_type
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance = self.__balance + amount
        else:
            print("Enter valid amount to deposit")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance = self.__balance - amount
        else:
            print("Enter valid amount to withdraw")

    def get_balance(self):
        return self.__balance 

person = BankAccount("Priya", "Savings", 5000)

print(f"Account Holder: {person.account_holder}")
print(f"Account Type: {person._account_type}")
print(f"Initial Balance: {person.get_balance()}") 

person.deposit(1000)
after_depsoit = person.get_balance()
print(f"After Deposit: {person.get_balance()}")

person.withdraw(2000)
after_withdrawal = person.get_balance()
print(f"After Withdrawal: {person.get_balance()}")








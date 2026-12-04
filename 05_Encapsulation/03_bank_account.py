class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance


person = BankAccount(5000)

#creates a new attribute 
person.__balance = 100000


print(person.__balance) #hence it takes the new assigned attribute value that a different attribute
print(person.get_balance()) #prints the original initial attribute 
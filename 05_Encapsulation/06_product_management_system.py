class Product:

    def __init__(self,name, price, stock):
        self.name = name 
        self. price = price
        self.stock = stock


    @property
    def price(self):
        return self.__price 

    @property
    def stock(self):
        return self.__stock

    @price.setter
    def price(self, new_price):
        if new_price <= 0:
            raise ValueError(" Price must be greater than 0")
        
        self.__price = new_price

    @stock.setter
    def stock(self, new_stock):
        if new_stock < 0:
            raise ValueError("Stock cannot be negative")
        else: 
            self.__stock = new_stock

    def add_stock(self, increase_quantity):
        if increase_quantity <= 0:
            raise ValueError(" Stock quantity must be greater than 0")
        else:
            self.__stock = self.__stock + increase_quantity

    def sell_product(self, decrease_quantity):
            if decrease_quantity <= 0 or decrease_quantity > self.__stock:
                raise ValueError(" Invalid selling quantity or insufficient stock")
            else:
                self.__stock = self.__stock - decrease_quantity

    def display_product(self):
        print(f"Product Name: {self.name}")
        print(f"Price: {self.__price}")
        print(f"Stock: {self.__stock}")

items = Product("Laptop", 50000, 12)
items.display_product()

items.price = 55000
items.display_product()

items.add_stock(5)
items.display_product()

items.sell_product(3)
items.display_product()

try:
    items.price = -1000
except ValueError as e:
    print(f"Error: {e}")


try:
    items.sell_product(20)
except ValueError as e:
    print(f"Error: {e}") 

items.display_product()







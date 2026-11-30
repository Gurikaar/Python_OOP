class Product:

    def __init__(self, product_name, price):
        self.product_name = product_name
        self.price = price
        self.original_price = price

    def apply_discount(self, discount):
        self.discount = discount
        self.price = self.price - discount

    def display(self):
        print(f"Product: {self.product_name}")
        print(f"Original price: {self.original_price}")
        print(f"Discount: {self.discount}")
        print(f"Final price: {self.price}")

obj = Product("Laptop", 50000)
obj.apply_discount(5000)
obj.display()


    
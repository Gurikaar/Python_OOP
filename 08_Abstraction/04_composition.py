class Inventory():

    def __init__(self,product_name,available_quantity):
        self.product_name = product_name
        self.available_quantity = available_quantity

    def check_availability(self, quantity):
          return quantity <= self.available_quantity

class Payment():

    def __init__(self, amount):
        self.amount = amount 

    def process_payment(self):
        print(f"Processing payment of {self.amount}")
        return True

class Shipping():

    def __init__(self,delivery_address):
        self.delivery_address = delivery_address

    def ship_order(self):
        print(f"Shipping order to {self.delivery_address}")

class Order():

    def __init__(self, product_name, available_quantity, amount, delivery_address):
        self.inventory = Inventory(product_name, available_quantity)
        self.payment = Payment(amount)
        self.shipping = Shipping(delivery_address)

    def place_order(self, quantity):

        print (f"Checking stock for {self.inventory.product_name}")

         # Validate quantity
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <=0:
            print("Order failed: Invalid quantity")
            return

        # Check inventory
        if not self.inventory.check_availability(quantity):
            print("Order failed: Insufficient stock")
            return

        # Process payment
        payment_success = self.payment.process_payment()

        if not payment_success:
            print("Order failed: Payment unsuccessful")
            return

        # Arrange shipping
        self.shipping.ship_order()

        print("Order placed successfully")


order = Order("Laptop", 10, 50000, "Bangalore")
order.place_order(10)

print()

order2 = Order("Laptop", 10, 50000, "Bangalore")
order.place_order(5)

print()

order3 = Order("Laptop", 10, 50000, "Bangalore")
order.place_order(15)

print()

order4 = Order("Laptop", 10, 50000, "Bangalore")
order.place_order(0)

print()

order5 = Order("Laptop", 10, 50000, "Bangalore")
order5.place_order(-2)

print()

order6 = Order("Laptop", 10, 50000, "Bangalore")
order6.place_order("five")





            



    

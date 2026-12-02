class ShoppingCart:

    def __init__(self):
        self.items = []
        self.total_price = 0

    def add_item(self, item_name, price):
        self.items.append({"name" : item_name , "price": price})
        self.total_price = self.total_price + price

    def remove_item(self, item_name):
        for i in self.items:
         if i["name"] == item_name:
            self.items.remove(i)
            self.total_price -= i["price"]
            print(f"{item_name} removed successfully")
            return

        print("Item not found")

    def display_cart(self):
        print(f"{self.items} :")
        print(f"{self.total_price} :")

    def calculate_total(self):
        return self.total_price

cart = ShoppingCart()

cart.add_item("Laptop", 50000)
cart.add_item("Mouse", 1000)
cart.add_item("Keyboard", 2000)

cart.display_cart()

cart.remove_item("Mouse")

cart.display_cart()

print("Final Total:", cart.calculate_total())




class Mobile:

    def __init__(self, brand, battery_percentage):
        self.brand = brand
        self.battery_percentage = battery_percentage
        self.current_percentage = battery_percentage

    def charge(self, charging_amount):
        new_percentage = self.battery_percentage + charging_amount
        if new_percentage <= 100:
            self.battery_percentage = new_percentage
        else:
            self.battery_percentage = 100

    def display(self):
        print(f"Brand: {self.brand}")
        print(f"Battery before charging: {self.current_percentage}%")
        print(f"Battery after charging: {self.battery_percentage}%")

obj = Mobile("Samsung", 60)
obj.charge(50)
obj.display()


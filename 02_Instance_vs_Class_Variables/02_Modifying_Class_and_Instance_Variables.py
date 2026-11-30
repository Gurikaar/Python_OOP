class Employee:

    company = "Google"

    def __init__(self, name):
        self.name = name

    def display(self):
        print(f"{self.name} {Employee.company}")

emp1 = Employee("Gagana")
emp2 = Employee("Rahul")

print("Before changing:")
emp1.display()
emp2.display()

print("\nAfter changing:")
Employee.company = "Microsoft"
emp1.name = "Gagana Sharma"
emp1.display()
emp2.display()
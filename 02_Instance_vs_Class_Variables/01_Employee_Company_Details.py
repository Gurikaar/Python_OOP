class Employee:
    company = "Google"

    def __init__(self, name, salary):
        self.name = name 
        self.salary = salary

    def display(self):
        print(f"Employee: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Company: {Employee.company}")

emp1 = Employee("Gagana", 800000)
emp2 = Employee("Rahul", 1000000)

emp1.display()
emp2.display()
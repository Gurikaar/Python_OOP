class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)

    def update_salary(self, new_salary):
        self.salary = new_salary

emp1 = Employee("Gagana", 200000)
emp2 = Employee("Gagana", 300000)

emp1.display()
emp2.display()
emp1.update_salary(250000)
emp1.display()

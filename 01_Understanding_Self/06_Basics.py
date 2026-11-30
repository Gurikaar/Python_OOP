class Employee:

    def __init__(self, employee, department, salary):
        self.employee = employee
        self.department = department 
        self.salary = salary 

    def update_department(self, new_department):
        self.department = new_department

    def increase_salary(self, new_salary):
        self.salary = self.salary + new_salary

    def display(self):
        print(f"Employee: {self.employee}")
        print(f"Department:{ self.department}")
        print(f"Salary: {self.salary}")

obj = Employee("Gagana", "QA", 800000)
print("Before updates:")
obj.display()

obj.update_department("Automation")
obj.increase_salary(50000)

print("\nAfter updates:")
obj.display()



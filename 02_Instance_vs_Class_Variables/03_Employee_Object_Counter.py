class Employee:
    employee_count = 0

    def __init__(self):
        Employee.employee_count +=1


    def display(self):
        print(f"Total employees: {Employee.employee_count}")

emp1 = Employee()
emp2 = Employee()
emp3 = Employee()

emp1.display()


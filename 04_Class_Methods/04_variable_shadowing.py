class Employee:

    company = "Google"

    @classmethod
    def change_company(cls, name):
        cls.company = name


emp1 = Employee()
emp2 = Employee()

emp1.company = "Amazon"

Employee.change_company("Microsoft")

print(Employee.company)
print(emp1.company)
print(emp2.company)
class Employee:

    company = "Google"

    def change_instance_company(self, name):
        self.company = name

    @classmethod
    def change_class_company(cls, name):
        cls.company = name


emp1 = Employee()
emp2 = Employee()

emp1.change_instance_company("Amazon")

print(emp1.company)
print(emp2.company)
print(Employee.company)

emp2.change_class_company("Microsoft")

print(emp1.company)
print(emp2.company)
print(Employee.company)
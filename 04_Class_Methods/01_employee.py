class Employee:

    company = "Google"

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

print(f"Current company: {Employee.company}")

Employee.change_company("Microsoft")

print(f"Updated company: {Employee.company}")
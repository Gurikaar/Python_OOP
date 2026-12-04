class EmployeeValidator:

    @staticmethod
    def is_valid_employee_id(employee_id):
        if employee_id.startswith("EMP"):
            digits = employee_id[3:]
            return len(digits) == 5 and digits.isdigit()
        else:
            return False 



        
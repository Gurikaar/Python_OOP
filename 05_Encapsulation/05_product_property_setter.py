class Student:

    def __init__(self, name, grade):
        self.name = name 
        self.__grade = grade


    @property
    def grade(self):
        return self.__grade

    @grade.setter
    def grade(self, new_grade):

        if new_grade < 0 or new_grade > 100:
            raise ValueError("Grade must be between 0 and 100")
            
        self.__grade = new_grade

student = Student("Rahul", 50)
print(f"Initial grade: {student.grade}")

student.grade = 95 
print(f"Updated grade: {student.grade}")

try:
    student.grade = 120
except ValueError as e:
    print(f"Error: {e}")

print(f"Updated grade: {student.grade}")

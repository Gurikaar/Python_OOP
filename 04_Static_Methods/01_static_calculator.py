class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b

add_result = Calculator.add(10,20)
mul_result = Calculator.multiply(10,20)

print(add_result)
print(mul_result)

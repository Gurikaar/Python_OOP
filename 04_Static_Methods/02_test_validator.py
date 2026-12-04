class TestValidator:

    @staticmethod
    def contains_only_digits(value):
        return value.isdigit()

data1 = TestValidator.contains_only_digits("12345")
data2 = TestValidator.contains_only_digits("12a45")
data3 = TestValidator.contains_only_digits("123 45")
data4 = TestValidator.contains_only_digits("")
data5 = TestValidator.contains_only_digits("007")

print(data1)
print(data2)
print(data3)
print(data4)
print(data5)

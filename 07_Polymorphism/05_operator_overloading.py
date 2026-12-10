class TestResult:

    def __init__(self, passed, failed):
        # Creating object attributes and assigning the values passed to the constructor
        self.passed = passed
        self.failed = failed

    def __add__(self, other):
        total_passed = self.passed + other.passed
        total_failed = self.failed + other.failed

        print(f"passed: {total_passed}")
        print(f"failed: {total_failed} ")

        return  TestResult(total_passed, total_failed)

    def __eq__(self, other):
        return self.passed == other.passed or self.failed == other.failed


result1 = TestResult(8, 2)
result2 = TestResult(5, 3)

result3 = result1 + result2

print(result1 == result2)
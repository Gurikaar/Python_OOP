class TestRunner:

    def run_tests(self, *tests, environment="qa"):

#Important to use conditions to access them one by one or else it takes it as tuples
        for i in tests:
            print(f"Running {i} in {environment} environment")

runner = TestRunner()
runner.run_tests("test_login")
runner.run_tests("test_login", environment="staging")
runner.run_tests(
    "test_login",
    "test_checkout",
    "test_payment"
)
runner.run_tests(
    "test_login",
    "test_checkout",
    environment="production"
)
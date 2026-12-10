class BasePage:

    def __init__(self, browser):
        self.browser = browser

    def navigate(self):
        print(f"Navigating using {self.browser}")

    def login(self):
        print("Generic Login")

class LoginPage(BasePage):
    def __init__(self, browser, username):
        super().__init__(browser)
        self.username = username

    def login(self):
        print(f"Logging in user: {self.username}")

class HomePage(BasePage):
    pass


login = LoginPage("Chrome", "Rahul")
home = HomePage("Firefox")

login.login()
home.login()

login.navigate()
home.navigate()

print(isinstance(login, LoginPage))
print(isinstance(login, BasePage))
print(isinstance(home, BasePage))